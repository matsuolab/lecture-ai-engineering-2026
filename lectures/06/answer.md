# 第6回 解答

## 演習

- `--list-tools` で見えたツール名と、第3回（`--mcp` なし）との違い：MCPなしの場合に、ツール名は[search_materials]となります。MCPがある場合には、ツール名は[glossary_search_glossary]です。
- `--mcp --trace` で見えたツール呼び出し（ツール名と引数）と、`requests` の回数：2回。ちなみに、　--mcpなしの場合には8回。
- MCP サーバーに公開したツールと、その説明文：[glossary_get_lecture_summary] 指定した回（1始まりの整数）の講義の要点を返す。
- fetch サーバーを足したときのツール呼び出し（ツール名と引数）：[fetch_fetch]
  引数: {"url": {"description": "URL to fetch", "format": "uri", "minLength": 1, "title": "Url", "type": "string"}, "max_length": {"default": 5000, "description": "Maximum number of characters to return.", "maximum": 999999, "minimum": 1, "title": "Max Length", "type": "integer"}, "start_index": {"default": 0, "description": "On return output starting at this character index, useful if a previous fetch was truncated and more context is required.", "minimum": 0, "title": "Start Index", "type": "integer"}, "raw": {"default": false, "description": "Get the actual HTML content of the requested page, without simplification.", "title": "Raw", "type": "boolean"}, "timeout_ms": {"default": 30000, "description": "How long to wait, in milliseconds, to connect to the server and for each read of its response before giving up. Raise it for a slow server or a large download; lower it to fail fast.", "maximum": 600000, "minimum": 100, "title": "Timeout Ms", "type": "integer"}}

## 宿題

- 取り組んだレベル：基礎 
- やったこと：HTTPでのサーバーを起動することを試しました。なお、doctringのところも一行足しました。
- 結果：起動の仕方として、HTTPでの方は複雑ですが、ポートとして固定のURLでリスニングされているので、独立のプロセスなので、Agentが終わることと一緒に終わる訳ではない。
- 気づき・疑問：HTTPでの起動の仕方にはちょっと時間かかりました。マカニズムが難しいので、少しAIの協力で実現しました。
