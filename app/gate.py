"""第8回: 品質ゲート。変更のたびに測り、悪くなったら止め、結果を run として記録する。

使い方:
    uv run --with mlflow==3.18.0 python -m app.gate                       # 段階0 → 段階1。結果を MLflow に記録する
    uv run --with mlflow==3.18.0 python -m app.gate --name 出典の指示なし   # run に名前を付ける
    uv run --with mlflow==3.18.0 python -m app.gate --repeat 3            # 同じ条件で3回測り、平均とばらつきを見る
    uv run python -m app.gate --stage 0                                   # 段階0だけ（APIキー不要。CI 向け）

記録を画面で見る:
    uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000

段階0: 回答を作らない検査。既存のテストを実行し、ベースラインから変わったものを表示する。LLM は呼ばない
段階1: 退行ケース（data/eval/lec08_regression.jsonl）で回答を作り、ルールで判定する。1件でも不合格なら止める
LLM による採点は使わない。安い検査から順に走らせる、という考え方に合わせている。
"""

import argparse
import hashlib
import json
import re
import statistics
import subprocess
import sys
import time
from contextlib import nullcontext
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GATE_CONFIG = ROOT / "data" / "eval" / "lec08_gate.json"
BASELINE = ROOT / "data" / "eval" / "lec08_baseline.json"
MLFLOW_DIR = ROOT / ".cache" / "mlflow"
EXPERIMENT = "lec08-gate"

# 回答の中の出典「第N回・PDF p.N」。N（回）を取り出す
CITATION = re.compile(r"第\s*(\d+)\s*回\s*[・･、,]?\s*PDF\s*p\.?\s*\d+")
PAGE_CITATION = re.compile(
    r"第\s*(\d+)\s*回\s*[・･、,]?\s*PDF\s*p\.?\s*(\d+)"
    r"((?:\s*[、,]\s*p\.?\s*\d+)*)"
)
PAGE_NUMBER = re.compile(r"p\.?\s*(\d+)")
CHECK_NAMES = {
    "citation": "出典",
    "searched": "検索",
    "no_search_error": "検索エラーなし",
    "expected_lecture": "根拠の回",
    "cited_pages_retrieved": "出典のページ",
}

# 答えを決めるもの（モデル・指示・参照データ・行動・物差し）と、run に記録する項目の対応
CATEGORIES = {
    "モデル": ["model"],
    "指示": ["instructions_sha"],
    "参照データ": ["index_sha", "embedding_model", "rag_top_k"],
    "行動（ツール）": ["tools_sha"],
    "物差し（評価セット）": ["eval_set", "eval_set_sha"],
}


def sha(data: bytes | str) -> str:
    """中身の指紋（ハッシュ）の先頭12文字。中身が1文字でも変われば別の値になる。"""
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()[:12]


def load_gate_config() -> dict:
    return json.loads(GATE_CONFIG.read_text(encoding="utf-8"))


def load_cases(config: dict) -> list[dict]:
    path = ROOT / config["eval_set"]
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_baseline() -> dict | None:
    return json.loads(BASELINE.read_text(encoding="utf-8")) if BASELINE.exists() else None


# ---------------------------------------------------------------- 記録（MLflow）
def start_recording():
    """MLflow があれば記録の準備をして返す。なければ None（記録せずに続ける）。"""
    try:
        import mlflow
    except ImportError:
        print("[run] MLflow が見つからないので、記録しません。"
              "記録するには `uv run --with mlflow==3.18.0 python -m app.gate` で実行してください")
        return None
    # app.agent を import する前に呼ぶ。後から呼ぶと、モデルとツールの呼び出しがトレースに残らない
    mlflow.pydantic_ai.autolog()
    MLFLOW_DIR.mkdir(parents=True, exist_ok=True)
    mlflow.set_tracking_uri(f"sqlite:///{MLFLOW_DIR / 'mlflow.db'}")
    if mlflow.get_experiment_by_name(EXPERIMENT) is None:
        # トレースの本体も .cache/mlflow/ に置く（指定しないと、実行した場所に mlruns/ ができる）
        mlflow.create_experiment(EXPERIMENT, artifact_location=(MLFLOW_DIR / "artifacts").as_uri())
    mlflow.set_experiment(EXPERIMENT)
    return mlflow


# ---------------------------------------------------------------- 版と指紋
def git_info() -> tuple[str, bool]:
    """今のコミットと、コミットしていない変更があるか。"""
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                                capture_output=True, text=True, check=True).stdout.strip()
        status = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT,
                                capture_output=True, text=True, check=True).stdout.strip()
        return commit, bool(status)
    except (OSError, subprocess.CalledProcessError):
        return "不明", False


def fingerprint(agent_module, config: dict) -> dict:
    """答えを決めるものの版と指紋を集める。LLM は呼ばない。"""
    from pydantic_ai.models.test import TestModel

    from app import config as app_config

    # モデルに見えるツール（名前・説明文・引数）を、LLM を呼ばない TestModel で読み出す
    probe = TestModel(call_tools=[])
    agent_module.agent.run_sync("ツール一覧", model=probe)
    tools = [{"name": t.name, "description": t.description, "parameters": t.parameters_json_schema}
             for t in probe.last_model_request_parameters.function_tools]
    index = app_config.RAG_DB
    return {
        "model": app_config.MODEL,
        "instructions_sha": sha(agent_module.INSTRUCTIONS),
        "tools_sha": sha(json.dumps(tools, ensure_ascii=False, sort_keys=True)),
        "index_sha": sha(index.read_bytes()) if index.exists() else "なし",
        "embedding_model": f"{app_config.EMBEDDING_MODEL} ({app_config.EMBEDDING_DIMENSIONS}次元)",
        "rag_top_k": app_config.RAG_TOP_K,
        "eval_set": f"{config['eval_set']} {config['eval_set_version']}",
        "eval_set_sha": sha((ROOT / config["eval_set"]).read_bytes()),
        "judge": "ルール判定（LLM 採点なし）",
    }


def changed_categories(current: dict, base: dict) -> list[str]:
    return [label for label, keys in CATEGORIES.items() if any(current.get(k) != base.get(k) for k in keys)]


# ---------------------------------------------------------------- 段階0
def stage0(current: dict, baseline: dict | None) -> bool:
    print("[段階0] テストを実行します（LLM を呼びません）")
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
                          cwd=ROOT, capture_output=True, text=True)
    lines = proc.stdout.strip().splitlines()
    print(f"  {lines[-1] if lines else proc.stderr.strip()[-200:]}")
    if baseline:
        changed = changed_categories(current, baseline["fingerprint"])
        if changed:
            print(f"  ベースラインから変わったもの: {'、'.join(changed)}（答えが変わりうるので、段階1で測る必要があります）")
        else:
            print("  ベースラインから変わったもの: なし（答えを決めるものは同じです。CI なら段階1を省けます）")
    else:
        print("  ベースライン（data/eval/lec08_baseline.json）はまだありません")
    if proc.returncode != 0:
        print(proc.stdout[-3000:])
        return False
    return True


# ---------------------------------------------------------------- 段階1
def extract_cited_pages(answer: str) -> set[tuple[int, int]]:
    cited_pages: set[tuple[int, int]] = set()
    for lecture_text, first_page_text, additional_pages in PAGE_CITATION.findall(answer):
        lecture = int(lecture_text)
        cited_pages.add((lecture, int(first_page_text)))
        cited_pages.update((lecture, int(page)) for page in PAGE_NUMBER.findall(additional_pages))
    return cited_pages


def check_answer(answer: str, called: list[str], search_errors: list[str], expect_lecture: int,
                 retrieved: set[tuple[int, int]]) -> dict:
    """ルールで判定する。どれも LLM を呼ばずに決まる。

    retrieved は、検索で取得したページの (回, ページ) の集まり。例: {(2, 51), (2, 52)}
    """
    cited = {int(n) for n in CITATION.findall(answer)}
    cited_pages = extract_cited_pages(answer)

    return {
        "citation": bool(cited),
        "searched": "search_materials" in called,
        "no_search_error": not search_errors,
        "expected_lecture": expect_lecture in cited,
        "cited_pages_retrieved": bool(cited_pages) and cited_pages <= retrieved,
    }


def run_case(agent, case: dict, model) -> dict:
    from pydantic_ai.messages import ToolCallPart, ToolReturnPart

    started = time.perf_counter()
    result = agent.run_sync(case["question"], model=model)
    elapsed = time.perf_counter() - started
    parts = [p for m in result.all_messages() for p in m.parts]
    called = [p.tool_name for p in parts if isinstance(p, ToolCallPart)]
    search_errors = []
    retrieved = set()  # 検索で取得したページの (回, ページ)
    for p in parts:
        if isinstance(p, ToolReturnPart) and p.tool_name == "search_materials":
            try:
                payload = json.loads(p.content)
            except (TypeError, ValueError):
                payload = {}
            if payload.get("error"):
                search_errors.append(payload["error"])
            retrieved |= {(hit["lecture"], hit["page"]) for hit in payload.get("results", [])}
    answer = str(result.output)
    checks = check_answer(answer, called, search_errors, case["expect_lecture"], retrieved)
    usage = result.usage
    return {
        "id": case["id"],
        "question": case["question"],
        "answer": answer,
        "checks": checks,
        "passed": all(checks.values()),
        "search_errors": search_errors,
        "retrieved": sorted(retrieved),
        "cited_pages": sorted(extract_cited_pages(answer)),
        "searches": called.count("search_materials"),
        "requests": usage.requests,
        "input_tokens": usage.input_tokens,
        "output_tokens": usage.output_tokens,
        # 推定コストは Decimal で返るので、JSON や MLflow に渡せる float にしておく
        "cost_usd": float(usage.cost) if usage.cost is not None else None,
        "latency_sec": round(elapsed, 2),
        "model_version": result.response.model_name,
    }


def run_case_with_retry(agent, case: dict, model, wait: float) -> dict:
    """レート制限（429）や混雑（503）のときは、待ってから2回まで再実行する。"""
    from pydantic_ai.exceptions import ModelHTTPError

    from app.config import api_error_message

    for attempt in range(3):
        try:
            return run_case(agent, case, model)
        except ModelHTTPError as e:
            if e.status_code not in (429, 503) or attempt == 2:
                raise
            print(f"  {api_error_message(e.status_code)}（{wait:.0f} 秒待って再実行します）")
            time.sleep(wait)


def print_case(r: dict) -> None:
    marks = "  ".join(f"{CHECK_NAMES[k]} {'✓' if ok else '✗'}" for k, ok in r["checks"].items())
    verdict = "合格" if r["passed"] else "不合格"
    print(f"  {r['id']:<14} {marks}  → {verdict}（モデル応答 {r['requests']} 回・{r['latency_sec']:.1f} 秒）")
    if not r["passed"]:
        for error in r["search_errors"]:
            print(f"      検索のエラー: {error}")
        if not r["checks"].get("cited_pages_retrieved", True):
            cited_pages = set(r.get("cited_pages", []))
            retrieved = set(r.get("retrieved", []))
            for lecture, page in sorted(cited_pages - retrieved):
                matching_lectures = {item_lecture for item_lecture, _ in retrieved}
                matching_pages = {item_page for _, item_page in retrieved}
                if lecture in matching_lectures and page in matching_pages:
                    reason = "回とページの組み合わせ違い"
                elif lecture in matching_lectures:
                    reason = "ページ違い"
                elif page in matching_pages:
                    reason = "回違い"
                else:
                    reason = "回・ページとも検索結果にありません"
                print(f"      引用不一致: 第{lecture}回 PDF p.{page}（{reason}）")
            retrieved_text = "、".join(
                f"第{lecture}回 PDF p.{page}" for lecture, page in sorted(retrieved)
            ) or "なし"
            print(f"      検索取得ページ（引用候補）: {retrieved_text}")
            print("      回答全文:")
            print(f"      {r['answer']}")
        else:
            print(f"      回答の冒頭: {r['answer'][:80].replace(chr(10), ' ')}…")


def summarize(rounds: list[list[dict]]) -> dict:
    """全ケース・全回の結果を、run の metrics にまとめる。"""
    flat = [r for one_round in rounds for r in one_round]

    def rate(key):
        return statistics.mean(r["checks"][key] for r in flat)

    def per_question(key):
        return statistics.mean(r[key] for r in flat)

    metrics = {
        "pass_rate": statistics.mean(r["passed"] for r in flat),
        "citation_rate": rate("citation"),
        "expected_lecture_rate": rate("expected_lecture"),
        "search_error_rate": 1 - rate("no_search_error"),
        "requests_per_question": per_question("requests"),
        "searches_per_question": per_question("searches"),
        "latency_sec": per_question("latency_sec"),
        # 1件だけ極端に遅いことがあるので、平均だけでなく中央値と最大値も残す
        "latency_sec_median": statistics.median(r["latency_sec"] for r in flat),
        "latency_sec_max": max(r["latency_sec"] for r in flat),
        "input_tokens": sum(r["input_tokens"] for r in flat),
        "output_tokens": sum(r["output_tokens"] for r in flat),
    }
    costs = [r["cost_usd"] for r in flat if r["cost_usd"] is not None]
    if costs:
        metrics["cost_usd"] = sum(costs)
    if len(rounds) > 1:
        # 回ごとの値のばらつき（標準偏差）。1回の点数ではなく、分布で記録する
        for key in ("pass_rate", "citation_rate"):
            per_round = [statistics.mean(r["passed"] if key == "pass_rate" else r["checks"]["citation"]
                                         for r in one_round) for one_round in rounds]
            metrics[f"{key}_std"] = statistics.stdev(per_round)
    return metrics


def print_summary(metrics: dict, baseline: dict | None) -> None:
    print("[集計]")
    labels = [("pass_rate", "退行ケースの合格率"), ("citation_rate", "出典付与率"),
              ("search_error_rate", "検索エラーの割合"), ("requests_per_question", "1回の質問のモデル応答")]
    for key, label in labels:
        value = metrics[key]
        text = f"{value:.2f}" + (f" ± {metrics[key + '_std']:.2f}" if key + "_std" in metrics else "")
        if baseline and key in baseline.get("metrics", {}):
            base = baseline["metrics"][key]
            text += f"（ベースライン {base:.2f}" + (
                f" ± {baseline['metrics'][key + '_std']:.2f}" if key + "_std" in baseline["metrics"] else "") + "）"
        print(f"  {label}: {text}")
    base_latency = (baseline or {}).get("metrics", {}).get("latency_sec")
    print(f"  1回の質問の時間: 平均 {metrics['latency_sec']:.1f} 秒・中央値 {metrics['latency_sec_median']:.1f} 秒・"
          f"最大 {metrics['latency_sec_max']:.1f} 秒" + (f"（ベースライン 平均 {base_latency:.1f} 秒）" if base_latency else ""))


# ---------------------------------------------------------------- 実行
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="品質ゲート：段階0（テスト）→ 段階1（退行ケース）")
    parser.add_argument("--stage", type=int, choices=[0, 1], default=1, help="どの段階まで走らせるか（既定 1）")
    parser.add_argument("--repeat", type=int, default=1, help="退行ケースを同じ条件で何回まわすか（既定 1）")
    parser.add_argument("--name", help="MLflow の run の名前（既定はコミット）")
    parser.add_argument("--wait", type=float, default=30, help="レート制限のときに待つ秒数（既定 30）")
    parser.add_argument("--no-record", action="store_true", help="MLflow に記録しない")
    parser.add_argument("--save-baseline", action="store_true", help="結果をベースラインとして保存する（講師用）")
    args = parser.parse_args(argv)

    mlflow = None if args.no_record else start_recording()
    from app import agent as agent_module  # autolog の後に import する（start_recording の説明）

    config = load_gate_config()
    baseline = load_baseline()
    if mlflow:
        mlflow.tracing.disable()  # ツール一覧を読むための TestModel の実行は、トレースに残さない
    current = fingerprint(agent_module, config)
    if mlflow:
        mlflow.tracing.enable()
    commit, dirty = git_info()
    name = args.name or (commit + ("+未コミットの変更" if dirty else ""))
    print(f"[条件] モデル {current['model']} ／ 指示 {current['instructions_sha']} ／ "
          f"評価セット {current['eval_set']} ／ コミット {commit}{'（未コミットの変更あり）' if dirty else ''}")

    with (mlflow.start_run(run_name=name) if mlflow else nullcontext()):
        if mlflow:
            mlflow.log_params({**current, "git_commit": commit, "git_dirty": dirty, "repeat": args.repeat})

        if not stage0(current, baseline):
            print("[判定] 不合格：段階0のテストが通りません。段階1（LLM を呼ぶ検査）は走らせずに止めます")
            if mlflow:
                mlflow.set_tags({"gate": "fail", "stopped_at": "stage0"})
            return 1
        if args.stage == 0:
            print("[判定] 段階0は合格です（段階1は走らせていません）")
            if mlflow:
                mlflow.set_tags({"gate": "pass", "stopped_at": "stage0"})
            return 0

        from pydantic_ai.exceptions import ModelHTTPError

        from app.config import api_error_message

        cases = load_cases(config)
        model = agent_module.build_model()
        print(f"[段階1] 退行ケース {len(cases)} 件で回答を作り、ルールで判定します（LLM を呼びます）")
        rounds = []
        try:
            for i in range(args.repeat):
                if args.repeat > 1:
                    print(f"  --- {i + 1} 回目 ---")
                one_round = []
                for case in cases:
                    r = run_case_with_retry(agent_module.agent, case, model, args.wait)
                    print_case(r)
                    one_round.append(r)
                rounds.append(one_round)
        except ModelHTTPError as e:
            print(api_error_message(e.status_code, str(e.body)[:200]))
            if mlflow:
                mlflow.set_tags({"gate": "error", "stopped_at": "stage1"})
            return 2

        metrics = summarize(rounds)
        passed = all(r["passed"] for one_round in rounds for r in one_round)
        print_summary(metrics, baseline)
        failed = sum(not r["passed"] for one_round in rounds for r in one_round)
        if passed:
            print("[判定] 合格：退行ケースはすべて合格しました")
        else:
            print(f"[判定] 不合格：退行ケースのうち {failed} 件が不合格です。この変更はゲートで止まります")

        versions = sorted({r["model_version"] for one_round in rounds for r in one_round})
        if mlflow:
            mlflow.log_param("model_version", ", ".join(versions))
            mlflow.log_metrics(metrics)
            mlflow.log_dict({"fingerprint": current, "rounds": rounds}, "gate_result.json")
            mlflow.set_tags({"gate": "pass" if passed else "fail", "stopped_at": "stage1"})
            mlflow.flush_trace_async_logging()
            print(f"[run] MLflow に記録しました（experiment: {EXPERIMENT} ／ run: {name}）")
            print("  画面で見るには、別のターミナルで次を実行します:")
            print("  uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000")

        if args.save_baseline:
            BASELINE.write_text(json.dumps({
                "measured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "model_version": versions, "repeat": args.repeat,
                "fingerprint": current, "metrics": metrics,
            }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"[baseline] {BASELINE.relative_to(ROOT)} に保存しました")

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
