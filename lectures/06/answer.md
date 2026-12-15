# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問：AIのつーるせんたくについて理解した。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装
- やったこと：新しいツールの作成
def get_lecture_summary_poem(lecture: int) -> str:
    """指定した回（1始まりの整数）の講義の要点を漢文の七言律詩にしたうえで、その書き下し分とともに両方とも返す。

    「七言律詩で第3回では何を学ぶ？」のように、回の内容や関係を聞かれたときに使う。
    """
    path = DATA_DIR / "lectures" / f"{lecture:02d}.md"
    if not path.exists():
        available = sorted(p.stem for p in (DATA_DIR / "lectures").glob("*.md"))
        return f"第{lecture}回の要点はまだありません。用意されている回: {', '.join(available)}"
    return path.read_text(encoding="utf-8")
を作成
- 結果：callされたtoolはget_lecture_summary_poemで存在する回においては七言律詩を作ったうえで、書き下し分も返した。存在しない回には存在しないことを明記した。
- 気づき・疑問："第2回では何を学びますか？五言絶句でか えしてください"と質問したら、glossary_get_lecture_summaryをcallしたうえで見事な五言絶句が返ってきた。このことからツールを作成しなくても、ＬＬＭが対応してくれる場合もあることが分かった。
