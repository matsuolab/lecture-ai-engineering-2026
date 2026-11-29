# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前（モデルに見えているツール名）：
  - glossary_search_glossary

- STEP 2 の [tool call]：
  ```text
  [tool call]   glossary_search_glossary({'query': '3レベル'})
  ```

- STEP 3 の [tool call]：

  ```text
  [tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
  ```

- STEP 4 の [tool call]：
  ```text
  [tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning overview'})
  ```


- 気づき・疑問：
  - 「宿題の3レベルとは？」と聞くと、モデルは質問から「3レベル」を検索語に選んだ。用語集から「宿題の3レベル」の定義が返り、AIモデルはその返り値をもとに回答を生成した。回答生成までにモデル応答は2回行われていた。
  - 同じ2つのツールが使える状態でも、宿題について聞くと用語集が、S3 のバージョニングについて聞くと `fetch_fetch` が呼ばれた。どのツールを使ったかは `[tool call]` で、何を取得したかは `[tool return]` で確認できた。
  - Step4でAWSサーバを追加して同じ質問をもう一度すると、`aws_aws___search_documentation`が呼び出され、モデル応答2回で回答が生成された。
  - Step4まで実装したあと、改めて「3レベル」について質問すると、`[tool call]`には`glossary_search_glossary`のみが呼び出されていた。「講座に固有のことを答える前に用語集を確認する」という指示が、このツール選択に影響したと考えられた。
  - AIエージェントに対する指示から、「用語集を使う」という指示を外して同じ質問をした場合でも、モデルは`glossary_search_glossary`のみを選択できるのか疑問に感じた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

### 取り組んだレベル：実装
### やったこと：

1. `make_quiz()`の作成

    `app/tools.py`に`make_quiz()`を追加した

    ```text
    def make_quiz(lecture: int) -> str:
        """指定した講義回の用語から1つを選び、復習用の問題と答えを返す。"""
        terms = [entry for entry in load_glossary() if entry["lecture"] == lecture]
        if not terms:
            return f"第{lecture}回の用語が見つかりませんでした。"

        term = random.choice(terms)
        return json.dumps(
            {
                "question": f"「{term['term']}」の意味は？",
                "answer": term["definition"],
            },
            ensure_ascii=False,
        )    
    ```

1. `make_quiz()`の公開

    `app/mcp_server.py`で`make_quiz()`を公開した
  
    ```text
    server.tool()(tools.make_quiz)
    ```

1. mcp_serverへの公開前後の比較

      質問内容
      - "第2回のクイズを作成して"<br>
        （ねらい）存在する講義回の質問をした場合のモデルへの伝わり方
      - "第99回のクイズを作って"<br>
        （ねらい）存在しない講義回（引数が範囲外のとき）の質問をした場合のモデルへの伝わり方
      - "MCPに関するクイズを作って"<br>
        （ねらい）用語集に存在する用語（MCP）の質問をした場合のモデルへの伝わり方
      - "IPアドレスに関するクイズを作って"<br>
        （ねらい）用語集に存在しない用語（IPアドレス）の質問をした場合のモデルへの伝わり方


### 結果：

- **`make_quiz` 公開後のツール一覧**（`uv run python -m app.mcp_agent --list-tools`）

  | サーバー名 | モデルに見えているツール名 | 用途 |
  |---|---|---|
  | glossary | `glossary_search_glossary` | 講座の用語を検索し、定義と講義回を返す。 |
  | glossary | `glossary_get_lecture_summary` | 指定した講義回の要点を返す。 |
  | glossary | `glossary_make_quiz` | 指定した講義回の用語を1つ選び、復習問題と答えを返す。今回追加したツール。 |
  | fetch | `fetch_fetch` | 指定したURLからWebページの内容を取得する。 |
  | aws | `aws_aws___read_documentation` | URLで指定したAWSドキュメントの本文を取得する。 |
  | aws | `aws_aws___search_documentation` | AWSドキュメントを検索し、該当箇所の本文とURLを返す。 |
  | aws | `aws_aws___list_regions` | AWSリージョンの一覧を返す。 |
  | aws | `aws_aws___get_regional_availability` | 指定したリージョンでAWSの製品や機能が利用可能かを調べる。 |
  | aws | `aws_aws___retrieve_skill` | 名前を指定してAWSのスキルの手順書や参照ファイルを取得する。 |

  `make_quiz` の公開前は8個、公開後は9個のツールがモデルに見えている状況だった。


- 質問：第2回のクイズを作成して

  | 公開状態 | 実際のツール呼び出し | ツールが返した内容 | モデルの最終回答 |
  |---|---|---|---|
  | 公開前 | `glossary_get_lecture_summary({'lecture': 2})` | 第2回「ファインチューニングとLoRA」の講義要点 | 講義要点をもとに、選択式の問題を3問作った。 |
  | 公開後 | `glossary_make_quiz({'lecture': 2})` | 「ファインチューニング」の意味を問う問題と正答の組 | 正答をヒントにして、記述式の問題を1問提示した。 |

- 質問：第99回のクイズを作って

  | 公開状態 | 実際のツール呼び出し | ツールが返した内容 | モデルの最終回答 |
  |---|---|---|---|
  | 公開前 | `glossary_get_lecture_summary({'lecture': 99})` | 第99回の要点はまだなく、要点を取得できる回は 01、02、03、04、06 と返った。 | 利用できる回を挙げ、別の回を指定するよう案内した。 |
  | 公開後 | `glossary_make_quiz({'lecture': 99})` | 「第99回の用語が見つかりませんでした。」 | クイズを作成できなかったと伝え、別の回を指定するよう案内した。 |


- 質問：MCPに関するクイズを作って

  | 公開状態 | 実際のツール呼び出し | ツールが返した内容 | モデルの最終回答 |
  |---|---|---|---|
  | 公開前 | `glossary_search_glossary({'query': 'MCP'})` | 第3回の用語「MCP（Model Context Protocol）」の定義が返った。 | MCPサーバーの役割とクライアントの例について、ヒント付きの選択問題を2問作った。モデル応答は2回。 |
  | 公開後 | `glossary_search_glossary({'query': 'MCP'})` → `glossary_make_quiz({'lecture': 3})` | 用語集からMCPの定義と講義回（第3回）が返り、続いてクイズツールから「『ツールの説明文』の意味は？」という問題と正答が返った。 | ツールやリソースを公開する側の名称（MCPサーバー）を問う選択問題を1問提示した。モデル応答は3回。 |

- 質問：IPアドレスに関するクイズを作って

  | 公開状態 | 実際のツール呼び出し | ツールが返した内容 | モデルの最終回答 |
  |---|---|---|---|
  | 公開前 | 呼び出しなし | — | IPアドレスの役割、IPv4の構造、プライベートIPとグローバルIPについて、選択問題を3問作った。モデル応答は1回。 |
  | 公開後 | `glossary_search_glossary({'query': 'IPアドレス'})` | 「用語集に『IPアドレス』は見つかりませんでした。」と返った。 | 用語集に該当項目がなかったことを伝え、IPv4とIPv6の違いを問う選択問題を1問提示した。モデル応答は2回。 |

`make_quiz` の公開後に `uv run pytest -q` を実行し、全25件のテストが通った。

### 気づき・疑問：
  - 第2回と第99回のどちらの質問でも、公開前後で呼ばれるツールが`make_quiz()`に変わったが、モデル応答はいずれも2回だった。
  - 第99回の用語が見つからなかったとき、`make_quiz()`は「第99回の用語が見つかりませんでした」と返した。このメッセージが`[tool return]`でモデルにわたり、モデルはクイズを作成できなかったと回答して終了した。
  - `make_quiz()`の公開後に用語集に存在する単語（MCP）を指定したところ、MCPサーバに登録していた関数（glossary_search_glossaryと、glossary_make_quiz）が順番に呼び出され、最終的にモデルがユーザへの回答を生成した。モデル応答は3回行われており、1・2回目はツールの呼び出し、3回目は回答生成のためにモデル応答が行われた。
  - 用語集に存在しない単語（IPアドレス）を指定したところ、`make_quiz()`登録前は、MCPで関数を呼び出すことなく、モデルが単独で問題を作成し、モデル応答は1回のみで一般的なクイズが生成された。一方、`make_quiz()`登録後は`glossary_search_glossary()`のツール呼び出しに留まっており、用語集にない単語として一般的な知識としての問題が生成された。
  - 事前にMCPサーバ側で関数をツールとして公開し、エージェント側に接続先を設定することで、モデルがそのツールを利用できることを確認した。
  - 質問に対する精度を向上させるためには、MCPサーバやtoolsの適切な設定と、モデルの選択が重要だと感じた。今回は同じモデルを使ったが、`make_quiz()`の公開前後で、同じ質問に対して選ばれたツールや最終回答に違い見られた。次は、使えるツールや質問をそろえたままモデルを変えたときに、同じような違いがでるのか確かめてみたい。

