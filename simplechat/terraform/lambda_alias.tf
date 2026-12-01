resource "aws_lambda_alias" "live" {
  name          = "live"
  description   = "Lecture 07 Blue/Green deployment"
  function_name = aws_lambda_function.chat.function_name

  # Greenへ100%切り替える
  function_version = "2"
}