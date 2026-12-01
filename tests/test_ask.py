from types import SimpleNamespace

from app import ask as ask_module


def test_ask_prints_elapsed_time_and_token_counts(monkeypatch, capsys):
    response = SimpleNamespace(
        text="テスト回答",
        usage_metadata=SimpleNamespace(prompt_token_count=1200, candidates_token_count=34),
    )

    class FakeModels:
        def generate_content(self, *, model, contents):
            assert model == ask_module.MODEL
            assert contents == "テスト質問"
            return response

    class FakeClient:
        def __init__(self, *, api_key):
            assert api_key == "test-key"
            self.models = FakeModels()

    clock_values = iter((1.0, 3.25))
    monkeypatch.setattr(ask_module.genai, "Client", FakeClient)
    monkeypatch.setattr(ask_module, "get_api_key", lambda: "test-key")
    monkeypatch.setattr(ask_module, "perf_counter", lambda: next(clock_values))

    assert ask_module.ask("テスト質問") == "テスト回答"
    output = capsys.readouterr().out
    assert "[time] モデル応答 2.25 秒" in output
    assert "[tokens] 入力 1,200 tokens / 出力 34 tokens" in output
