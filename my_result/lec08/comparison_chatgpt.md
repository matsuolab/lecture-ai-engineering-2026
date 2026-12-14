# lec08: Copilotとのやり取り記録

このファイルは、第8回の演習について Copilot とやり取りした内容をまとめたものです。

## 1. ターミナルでコマンドを打つ方法

### 質問

添付画像では MLflow サーバーが起動中です。このターミナルからコマンドを打つには、どのようにすればよいですか？

### 回答

サーバーを停止してコマンドを打つ場合は、ターミナルをクリックして `Ctrl + C` を押します。プロンプトが戻ったら、通常のコマンドを入力できます。

サーバーを動かしたまま別のコマンドを打つ場合は、新しいターミナルを開きます。VS Codeでは `Ctrl + Shift +` を押してからバッククィートキーを押すか、メニューの `Terminal` → `New Terminal` を選びます。

## 2. MLflow サーバーの `Address already in use`

### 質問

次のエラーはどのように回避すればよいですか？

```bash
uv run --with mlflow==3.18.0 mlflow server \
  --backend-store-uri sqlite:///.cache/mlflow/mlflow.db \
  --port 5000
```

```text
ERROR: [Errno 98] Address already in use
Running the mlflow server failed: The server process exited with code 3.
```

### 回答

`5000` 番号のポートが、すでに別の MLflow サーバーに使われているためです。確認したところ、PID `23839` の MLflow サーバーがポート `5000` を使用していました。

既存のサーバーを使う場合は、ブラウザで次を開きます。

```text
http://127.0.0.1:5000
```

既存サーバーを停止する場合は、サーバーを起動したターミナルで `Ctrl + C` を押します。ターミナルが見つからない場合は、確認済みの PID を指定して停止できます。

```bash
kill 23839
```

既存サーバーを残したまま新しく起動する場合は、別のポートを使います。

```bash
uv run --with mlflow==3.18.0 mlflow server \
  --backend-store-uri sqlite:///.cache/mlflow/mlflow.db \
  --port 5001
```

ブラウザでは次を開きます。

```text
http://127.0.0.1:5001
```

ポート `5000` を使用しているプロセスは、次のコマンドで確認できます。

```bash
ss -ltnp 'sport = :5000'
```

共有環境では `pkill` を使うと他のプロセスまで停止する可能性があるため、PID を指定した `kill` を使う方が安全です。

## 3. 検索結果 JSON の意味

### 質問

次のような検索結果の JSON が返ってきました。これは何を意味していますか？

```json
{
  "results": [
    {
      "page_id": "...",
      "document_id": "...",
      "lecture": "...",
      "document_title": "...",
      "section": "...",
      "title": "...",
      "page": "...",
      "content": "...",
      "distance": ...
    }
  ]
}
```

### 回答

`results` は検索結果の配列です。各要素は、検索に一致した資料のページ情報と本文を表します。

- `page_id`: ページの識別子
- `document_id`: 資料・文書の識別子
- `lecture`: 講義名
- `document_title`: 資料のタイトル
- `section`:章・セクション
- `title`: ページまたは見出しのタイトル
- `page`: ページ番号
- `content`: 検索結果として取得された本文
- `distance`: 検索クエリとの距離。値が小さいほど類似度が高い

添付画像では、値の詳細を省略して JSON の構造だけを表示しています。実際には `results` の中に複数の検索結果が入ります。

## 4. 結果フォルダへの保存

### 質問

今回のこの会話を、結果フォルダの `08` にいつも通りファイルを作って保存してください。

### 回答

第8回の結果フォルダである `my_result/lec08` に、`comparison_chatgpt.md` を作成し、この会話の内容を保存しました。
