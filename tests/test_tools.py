"""ツールのテスト（LLMもAPIキーも使わない）。"""

import json

from app import tools


def test_glossary_ids_are_unique_and_related_links_exist():
    terms = tools.load_glossary()
    ids = [t["id"] for t in terms]
    assert len(ids) == len(set(ids))
    for t in terms:
        for r in t["related"]:
            assert r in ids, f"{t['id']} の related に存在しない id: {r}"


def test_search_finds_term_by_name_and_alias():
    for query in ["LoRA", "lora", "Low-Rank Adaptation"]:
        hits = json.loads(tools.search_glossary(query))
        assert hits[0]["term"] == "LoRA", query


def test_search_finds_course_specific_term():
    hits = json.loads(tools.search_glossary("lecNN-start"))
    assert hits[0]["term"] == "lecNN-start タグ"


def test_search_limits_number_of_results():
    hits = json.loads(tools.search_glossary("エージェント"))
    assert 1 <= len(hits) <= tools.MAX_RESULTS


def test_search_reports_not_found():
    assert "見つかりませんでした" in tools.search_glossary("存在しない用語xyz")


def test_lecture_summary():
    assert "エージェント" in tools.get_lecture_summary(3)
    assert "まだありません" in tools.get_lecture_summary(99)


def test_make_quiz_reports_no_terms_and_lists_available_lectures():
    assert tools.make_quiz(8) == (
        "第8回は用語が見つからないため、確認問題を作成できません。"
        "確認問題を作成できるのは第1回、第2回、第3回、第4回、第6回です。"
    )


def test_make_quiz_uses_course_range_and_available_lectures():
    assert tools.make_quiz(14) == (
        "第14回の講義は存在しません。存在する講義は第1回~第13回です。"
        "確認問題を作成できるのは第1回、第2回、第3回、第4回、第6回です。"
    )


def test_make_quiz_rejects_nonpositive_lecture():
    assert tools.make_quiz(0) == (
        "第0回の講義は存在しません。存在する講義は第1回~第13回です。"
        "確認問題を作成できるのは第1回、第2回、第3回、第4回、第6回です。"
    )


def test_make_quiz_reports_no_terms_for_existing_lecture():
    assert tools.make_quiz(5) == (
        "第5回は用語が見つからないため、確認問題を作成できません。"
        "確認問題を作成できるのは第1回、第2回、第3回、第4回、第6回です。"
    )


def test_make_quiz_accepts_lecture_13_even_without_terms():
    assert tools.make_quiz(13).startswith("第13回は用語が見つからないため")


def test_make_quiz_excludes_answer_file_term(monkeypatch):
    monkeypatch.setattr(
        tools.random,
        "choice",
        lambda terms: next(
            (term for term in terms if term["id"] == "answer-md"),
            terms[0],
        ),
    )

    question = json.loads(tools.make_quiz(1))["question"]

    assert question != "「answer.md」の意味は？"
    assert json.loads(tools.search_glossary("answer.md"))[0]["term"] == "answer.md"


def test_default_question_of_lecture1_is_answerable_from_glossary():
    """第1回の既定の質問（app.ask）は、第3回のエージェントが用語集で正しく答えられること。"""
    from app.ask import DEFAULT_QUESTION

    assert "3レベル" in DEFAULT_QUESTION
    hits = json.loads(tools.search_glossary("3レベル"))
    assert hits[0]["term"] == "宿題の3レベル"
