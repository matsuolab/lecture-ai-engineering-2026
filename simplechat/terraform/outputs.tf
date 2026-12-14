output "aws_account_id" {
  description = "AWS account ID for the deployment (redact as needed when sharing)"
  value       = data.aws_caller_identity.current.account_id
}

output "aws_region" {
  description = "Deployment region"
  value       = data.aws_region.current.region
}

output "cloudfront_url" {
  description = "Public application URL (CloudFront)"
  value       = "https://${aws_cloudfront_distribution.website.domain_name}"
}

output "api_gateway_url" {
  description = "API Gateway stage URL"
  value       = "${aws_api_gateway_stage.prod.invoke_url}/"
}

output "chat_api_endpoint" {
  description = "Chat API URL used by the frontend"
  value       = local.chat_api_endpoint
}

output "model_id" {
  description = "Bedrock model ID invoked by Lambda"
  value       = var.model_id
}

output "chat_lambda_function_name" {
  description = "Chat Lambda function name for logs and testing"
  value       = aws_lambda_function.chat.function_name
}

output "user_pool_id" {
  description = "Cognito user pool ID"
  value       = aws_cognito_user_pool.chatbot.id
}

output "user_pool_client_id" {
  description = "Cognito user pool client ID"
  value       = aws_cognito_user_pool_client.chatbot.id
}

output "website_bucket_name" {
  description = "S3 bucket name for frontend files"
  value       = aws_s3_bucket.website.bucket
}

output "cloudfront_distribution_id" {
  description = "CloudFront distribution ID for cache invalidation and other operations"
  value       = aws_cloudfront_distribution.website.id
}
