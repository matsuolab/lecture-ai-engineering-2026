# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：
  glossary_search_glossary

- STEP 2 の [tool call]：
  glossary_search_glossary({'query': '3レベル'})

- STEP 3 の [tool call]：
  fetch_fetch({'url': 'https://modelcontextprotocol.io/'})

- STEP 4 の [tool call]：
  aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})
  aws_aws___search_documentation({'search_phrase': 'What is S3 Versioning Amazon S3 Developer Guide'})

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

### 取り組んだレベル
実装

### やったこと
指定した講義回の復習クイズを作成するための教材を返す
make_quiz関数を実装し、MCPサーバーのツールとして公開した。
また、範囲外の講義回を指定した場合には、
クイズを作成できない旨と利用可能な講義回を返すようにした。

### 結果
ツール数が7個から8個に増えたことを確認した。

正常系では、第2回を指定し、講義内容に基づいた
復習クイズが3問生成された。

[tool call] glossary_make_quiz({'lecture': 2})

異常系では、第99回を指定し、利用可能な講義回が
ユーザーに案内された。

[tool call] glossary_make_quiz({'lecture': 99})

[tool return] 第99回のクイズは作成できません。
利用可能な講義回: 01, 02, 03, 04, 06

pytestでは20件成功、3件失敗となったが、
変更前にも同じテストが失敗することを確認した。
今回の実装による新たなテスト失敗は確認されなかった。

### 気づき・疑問
エージェント側のコードを変更せずに新しいツールを
追加できることから、MCPの拡張性を実感した。

また、入力値の妥当性をプログラム側で判定し、
その結果をLLMが解釈して自然な文章で回答するという
役割分担が重要だと感じた。

一方で、ツールの返却内容とLLMの回答には若干の
意味の違いが生じる場合があるため、ツールの説明文や
返却メッセージの設計も重要だと感じた。