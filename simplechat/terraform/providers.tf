provider "aws" {
  region = var.aws_region

  # Prevent Terraform from deploying resources to an unintended account.
  # If terraform.tfvars specifies your AWS account ID, Terraform rejects
  # plan and apply when credentials belong to a different account.
  allowed_account_ids = var.allowed_account_ids

  # Tags applied to all resources created by this provider
  default_tags {
    tags = {
      Project     = var.project_name
      Environment = "Dev"
      ManagedBy   = "Terraform"
    }
  }
}

# Data sources for the deployment account and region
data "aws_caller_identity" "current" {}
data "aws_region" "current" {}
