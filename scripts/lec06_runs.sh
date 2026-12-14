#!/usr/bin/env bash
# 第6回: 演習 STEP 1〜4 の実行をまとめて行い、出力を lectures/06/runs/ に保存する。
# 使い方（Codespaces で、GEMINI_API_KEY を登録した状態で）: bash scripts/lec06_runs.sh
#   一部だけやり直す: bash scripts/lec06_runs.sh step4_aws
# 無料枠のレート制限を避けるため、実行の間に WAIT 秒待つ（既定 30 秒）。
set -u
cd "$(dirname "$0")/.."
OUT=lectures/06/runs
WAIT="${WAIT:-30}"
export PYDANTIC_AI_NO_BANNER=1
mkdir -p "$OUT"

Q2="What are the '3 levels' in the AIE2026 course homework?"
Q3="Summarize the opening section of https://modelcontextprotocol.io/ in Japanese in three lines"
Q4="Search the AWS documentation and explain Amazon S3 versioning in 2 lines"

# 名前 / 質問（空 = --list-tools）
RUNS=(
  "step1_list|"
  "step2_glossary|$Q2"
  "step3_fetch|$Q3"
  "step4_aws|$Q4"
)

{ echo "date: $(date -Is)"; echo "commit: $(git rev-parse --short HEAD)"; echo "model: ${AIE_MODEL:-gemini-3.5-flash-lite (default)}"; } > "$OUT/_meta.txt"

first=1
for run in "${RUNS[@]}"; do
  IFS='|' read -r name question <<< "$run"
  if [ "$#" -gt 0 ] && [[ ! " $* " =~ " $name " ]]; then continue; fi
  echo "=== $name"
  if [ -z "$question" ]; then
    uv run python -m app.mcp_agent --list-tools > "$OUT/$name.txt" 2>&1
    grep -E '^\[server\]|^モデルに見えている|^\[' "$OUT/$name.txt"
    continue
  fi
  [ "$first" -eq 1 ] || sleep "$WAIT"
  first=0
  uv run python -m app.mcp_agent --trace "$question" > "$OUT/$name.txt" 2>&1
  grep -E '^\[tool call\]|^\[tool error\]|^\[usage\]' "$OUT/$name.txt" || tail -3 "$OUT/$name.txt"
done
echo "保存先: $OUT/  →  git add $OUT && git commit -m 'Lecture 6 runs' && git push"
