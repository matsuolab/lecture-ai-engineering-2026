# 第7回 解答

## 演習

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
# aws_lambda_function.chat will be created
# （Terraform plan 出力の aws_lambda_function.chat ブロックを機微情報マスク済みで記載）
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`：EYO30QO13KZ2I
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-05T03:58:03 START RequestId: b7028928-849b-4889-b8cc-605bc3c1fb82 Version: $LATEST
2026-12-05T03:58:05 Initialized Bedrock client in region: us-east-1
2026-12-05T03:58:05 Processing message: konnnitiwa
2026-12-05T03:58:05 Using model: us.amazon.nova-lite-v1:0
2026-12-05T03:58:06 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは (Konnichiwa) is a Japanese greeting that means \"Hello\" or \"Good afternoon.\""}]}}, "usage": {"inputTokens": 4, "outputTokens": 114, "totalTokens": 118}}
2026-12-05T03:58:06 END RequestId: b7028928-849b-4889-b8cc-605bc3c1fb82
```

- 気づき・疑問：`allowed_emails` が初期値のままだと plan 段階でエラーになるため、事前に自分のメールアドレスへ設定する必要があった。

## 宿題

- どこまで進んだか：基礎
- やったこと：Terraform で S3・CloudFront・Cognito・API Gateway・Lambda・CloudWatch Logs を us-east-1 に構築し、ブラウザからログインして `us.amazon.nova-lite-v1:0` とのチャット応答と Lambda ログを確認した。
- 基礎の記録（動作・公開範囲・構成・月額試算）：CloudFront 経由で画面を表示し、Cognito 認証後に `POST /chat`（API Gateway + Lambda）から Bedrock（`us.amazon.nova-lite-v1:0`）を呼び出して応答を確認した。非公開 S3 + CloudFront と Cognito 認証で保護し、小規模検証であれば無料枠またはごく少額の範囲に収まりやすい。
- AI ツールを使った箇所と、自分で確かめた範囲：plan の切り分けや解答文面の作成に AI を使い、コマンド実行・設定・画面操作・ログ確認・機微情報チェックは自分で行った。
- 気づき・疑問：会話履歴が蓄積されることで入力トークン数が増える挙動をログで確認できた。

## 片付け

- 片付けの状況：後で行う（予定の時期：提出後）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
