# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
  - app.agent : search_glossary, get_lecture_summary, make_quiz, search_materials
  - app.mcp_agent : glossary_search_glossary
- STEP 2 の [tool call]： glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]： fetch_fetch({'url': 'https://modelcontextprotocol.io/'}), glossary_search_glossary({'query': 'MCP'})
- STEP 4 の [tool call]： aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
- 気づき・疑問： web上に公開されているサーバーとローカルなサーバーとでは速さの違いを感じるため、より安定性を重視するにはローカルなサーバーを選択するのがいいのではないかと思った。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：mcp_server.pyにget_lecture_summaryを追加した
- 結果： エージェントから見えるツールとしてget_lecture_summaryが増えた。「第二回では何を学びますか？」という質問に対してglossary_get_lecture_summary({'lecture': 2})が呼ばれた。テストはすべて通った
トークンは5,942 tokens / 254 tokens
- 気づき・疑問：
この宿題により簡単にツールを追加できることは分かったが、app.agentでは1,586 tokens / 334 tokensであり、入力トークンは大幅に増えてしまっていることが分かった。このことについて気になったため、mcp_agentのツールをmcp_server.pyで定義したもののみにしぼって再度計測した。そうすると1,274 tokens/ 223 tokens となり入力トークン数は改善された。出力トークン数に関しては、app.agentの回答では回答時間やコストの情報も追加されるのでそれで十分に説明可能である。このことより、mcp_serverでは便利さゆえにツールを次々に追加するのではなく、その場面に応じた必要なものだけを選定することが大事であると感じた。