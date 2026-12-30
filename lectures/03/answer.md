# 第3回 解答

## 演習

- 第1回（素のLLM）とエージェントの回答の違い：根拠となる回やPDFの名前を述べている
- `--trace` で見えたツール呼び出し（ツール名と引数）：search_materials({'query': 'RSI'})
- 1つの質問での LLM 呼び出し回数（`requests`）：3
- 追加したツールと、docstring に書いた説明：
```def make_quiz(lecture: int) -> str:
    """指定した回の用語から1つを選び、確認問題と答えを返す。
    「第二回の確認問題を出して」のように、復習用の問題を求められた時に使う。"""
    terms = [
        term for term in load_glossary()
        if term["lecture"] == lecture
    ]
    if not terms:
        return f"第{lecture}回の用語は見つかりませんでした。"

    term = random.choice(terms)
    return json.dumps(
        {
            "question": f"「{term['term']}」の意味は？",
            "answer": term["definition"],
        },
        ensure_ascii=False,
    )
```

## 宿題

- 取り組んだレベル：基礎 / 実装 / 発展
- やったこと：　基礎　システムプロンプトに 絶対に間違った情報は伝えない。確信できない情報のときはその旨を伝える。とかく
- 結果：　確信を持ってお答えできる情報がないため、この点については資料からは確認できません。と書かれた
- 気づき・疑問：システムプロンプトが思ったよりも正確で、ちゃんとモデルに伝わっていることが確認できた。
