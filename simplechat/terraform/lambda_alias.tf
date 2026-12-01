resource "aws_lambda_alias" "live" {
  name             = "live"
  description      = "Lecture 07 Blue/Green deployment"
  function_name    = aws_lambda_function.chat.function_name

  # 安定版Blueに戻す
  function_version = "1"
}