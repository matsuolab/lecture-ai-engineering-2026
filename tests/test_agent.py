
"""エージェントの配線テスト。

TestModel は実際のLLMを呼ばない偽モデル。
APIキーや利用枠を使わずにツールの動作を確認する。
"""

import json

from pydantic_ai import DeferredToolRequests, DeferredToolResults
from pydantic_ai.messages import ToolCallPart, ToolReturnPart
from pydantic_ai.models.test import TestModel

from app.agent import agent
from app import tools


def _parts(result, kind):
    return [
        p
        for m in result.all_messages()
        for p in m.parts
        if isinstance(p, kind)
    ]


def test_base_tools_are_registered_and_called(monkeypatch):
    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [])

    model = TestModel()
    with agent.override(model=model):
        result = agent.run_sync("LoRAとは？")

    offered = {t.name for t in model.last_model_request_parameters.function_tools}
    assert "search_materials" in offered

    called = {p.tool_name for p in _parts(result, ToolCallPart)}
    assert "search_materials" in called
    assert result.output


def test_material_result_reaches_the_model(monkeypatch):
    hit = {
        "page_id": "lec02-main-p052",
        "lecture": 2,
        "page": 52,
        "content": "元の重みは固定",
    }
    monkeypatch.setattr("app.retrieval.search", lambda *args, **kwargs: [hit])

    model = TestModel(call_tools=["search_materials"])
    with agent.override(model=model):
        result = agent.run_sync("RAGとは？")

    returns = _parts(result, ToolReturnPart)
    assert returns
    assert returns[0].tool_name == "search_materials"
    assert json.loads(returns[0].content)["results"] == [hit]


def test_make_quiz_is_registered():
    model = TestModel(call_tools=["make_quiz"])

    with agent.override(model=model):
        result = agent.run_sync("第2回の確認問題を出して")

    called = {p.tool_name for p in _parts(result, ToolCallPart)}
    assert "make_quiz" in called


def test_save_learning_log_is_saved_after_approval(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "LEARNING_LOG_DIR", tmp_path)
    model = TestModel(call_tools=["save_learning_log"])

    with agent.override(model=model):
        first = agent.run_sync("学習の記録を保存して")

        assert isinstance(first.output, DeferredToolRequests)
        assert len(first.output.approvals) == 1
        assert list(tmp_path.iterdir()) == []

        call = first.output.approvals[0]

        agent.run_sync(
            None,
            message_history=first.all_messages(),
            deferred_tool_results=DeferredToolResults(
                approvals={call.tool_call_id: True}
            ),
        )

    saved_files = list(tmp_path.iterdir())
    assert len(saved_files) == 1
    assert saved_files[0].read_text(encoding="utf-8") == call.args["content"]


def test_save_learning_log_is_not_saved_when_denied(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "LEARNING_LOG_DIR", tmp_path)
    model = TestModel(call_tools=["save_learning_log"])

    with agent.override(model=model):
        first = agent.run_sync("学習の記録を保存して")

        assert isinstance(first.output, DeferredToolRequests)
        assert len(first.output.approvals) == 1

        call = first.output.approvals[0]

        agent.run_sync(
            None,
            message_history=first.all_messages(),
            deferred_tool_results=DeferredToolResults(
                approvals={call.tool_call_id: False}
            ),
        )

    assert list(tmp_path.iterdir()) == []
