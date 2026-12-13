"""第8回: 品質ゲートのテスト（APIキー不要）。

FunctionModel は、決めたとおりに応答する偽モデル。1回目は検索を呼び、2回目に回答を返す。
回答に出典があるかどうかで、ゲートの判定が変わることを確かめる。
"""

import json

from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import FunctionModel

from app import agent as agent_module
from app import gate

HIT = {"page_id": "lec02-main-p052", "lecture": 2, "page": 52, "content": "元の重みは固定し、差分だけを学習する"}
CASE = {"id": "lec02-lora", "question": "LoRAは何を固定しますか？", "expect_lecture": 2}


def fake_model(answer: str) -> FunctionModel:
    def respond(messages, info):
        searched = any(isinstance(p, ToolReturnPart) for m in messages for p in m.parts)
        if not searched:
            return ModelResponse(parts=[ToolCallPart("search_materials", {"query": "LoRA"})])
        return ModelResponse(parts=[TextPart(answer)])

    return FunctionModel(respond)


def test_citation_rule():
    searched, pages = ["search_materials"], {(2, 52)}
    assert gate.check_answer("元の重みは固定します（第2回・PDF p.52）", searched, [], 2, pages)["citation"]
    assert gate.check_answer("第2回 PDF p.51, p.52 を参照", searched, [], 2, pages)["expected_lecture"]
    assert gate.check_answer("第2回 PDF p.51, p.52 を参照", searched, [], 2, pages)["cited_pages_retrieved"] is False
    assert gate.check_answer("第2回 PDF p.52 を参照", searched, [], 2, pages)["cited_pages_retrieved"]
    assert not gate.check_answer("第2回 PDF p.99 を参照", searched, [], 2, pages)["cited_pages_retrieved"]
    checks = gate.check_answer("元の重みは固定します。", searched, [], 2, pages)
    assert not checks["citation"] and not checks["expected_lecture"]
    assert not gate.check_answer("（第3回・PDF p.12）", searched, [], 2, pages)["expected_lecture"]


def test_case_passes_with_citation(monkeypatch):
    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [HIT])
    r = gate.run_case(agent_module.agent, CASE, fake_model("元の重みは固定します（第2回・PDF p.52）"))
    assert r["passed"]
    assert r["searches"] == 1 and r["requests"] == 2
    assert r["retrieved"] == [(2, 52)]


def test_case_result_can_be_saved_as_json(monkeypatch):
    """結果は MLflow とベースラインのファイルに JSON で保存する。保存できない型が混ざらないこと。"""
    from decimal import Decimal

    from pydantic_ai.usage import RunUsage

    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [HIT])
    monkeypatch.setattr(RunUsage, "cost", property(lambda self: Decimal("0.000123")), raising=False)
    r = gate.run_case(agent_module.agent, CASE, fake_model("元の重みは固定します（第2回・PDF p.52）"))
    assert r["cost_usd"] == 0.000123
    metrics = gate.summarize([[r], [r]])
    assert metrics["latency_sec_median"] <= metrics["latency_sec_max"]
    json.dumps({"rounds": [[r]], "metrics": metrics})


def test_case_fails_without_citation(monkeypatch):
    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [HIT])
    r = gate.run_case(agent_module.agent, CASE, fake_model("元の重みは固定します。"))
    assert not r["passed"]
    assert not r["checks"]["citation"] and r["checks"]["searched"]


def test_search_error_is_detected(monkeypatch):
    def broken(*args, **kwargs):
        raise FileNotFoundError("検索DBがありません。")

    monkeypatch.setattr("app.retrieval.search", broken)
    r = gate.run_case(agent_module.agent, CASE, fake_model("（第2回・PDF p.52）"))
    assert not r["checks"]["no_search_error"] and not r["passed"]


def test_print_case_shows_full_answer_when_cited_page_is_not_retrieved(capsys):
    answer = "短い回答の冒頭。\n回答の最後にある内容です。"
    gate.print_case({
        "id": "lec03-loop",
        "checks": {"cited_pages_retrieved": False},
        "passed": False,
        "requests": 2,
        "latency_sec": 1.0,
        "search_errors": [],
        "answer": answer,
        "cited_pages": [(3, 52)],
        "retrieved": [(2, 52)],
    })

    output = capsys.readouterr().out
    assert "引用不一致: 第3回 PDF p.52（回違い）" in output
    assert "検索取得ページ（引用候補）: 第2回 PDF p.52" in output
    assert "回答全文:" in output
    assert answer in output


def test_print_case_identifies_wrong_page(capsys):
    gate.print_case({
        "id": "lec03-loop",
        "checks": {"cited_pages_retrieved": False},
        "passed": False,
        "requests": 2,
        "latency_sec": 1.0,
        "search_errors": [],
        "answer": "回答（第3回・PDF p.99）",
        "cited_pages": [(3, 99)],
        "retrieved": [(3, 52)],
    })

    output = capsys.readouterr().out
    assert "引用不一致: 第3回 PDF p.99（ページ違い）" in output
    assert "検索取得ページ（引用候補）: 第3回 PDF p.52" in output


def test_print_case_keeps_answer_excerpt_for_other_failures(capsys):
    answer = "短い回答の冒頭。" + "続き" * 50
    gate.print_case({
        "id": "lec03-loop",
        "checks": {"cited_pages_retrieved": True, "citation": False},
        "passed": False,
        "requests": 2,
        "latency_sec": 1.0,
        "search_errors": [],
        "answer": answer,
    })

    output = capsys.readouterr().out
    assert "回答の冒頭:" in output
    assert "回答全文:" not in output
    assert answer not in output


def test_fingerprint_detects_instruction_change(monkeypatch):
    config = gate.load_gate_config()
    before = gate.fingerprint(agent_module, config)
    monkeypatch.setattr(agent_module, "INSTRUCTIONS", agent_module.INSTRUCTIONS + "- 口調はていねいにする。\n")
    after = gate.fingerprint(agent_module, config)
    assert gate.changed_categories(after, before) == ["指示"]


def test_regression_cases_are_well_formed():
    """ゲートを守るテスト。退行ケースの形が崩れたら、段階0で止まる。"""
    config = gate.load_gate_config()
    assert config["eval_set_version"].startswith("v")
    cases = gate.load_cases(config)
    assert cases
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "id が重複しています"
    for c in cases:
        assert c["question"].strip()
        assert isinstance(c["expect_lecture"], int) and 1 <= c["expect_lecture"] <= 13
    json.dumps(cases, ensure_ascii=False)
