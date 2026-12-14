variable "aws_region" {
  description = "AWS region for the deployment"
  type        = string
  default     = "us-east-1"
}

variable "allowed_account_ids" {
  description = "AWS account IDs allowed for this deployment. null removes the restriction."
  type        = list(string)
  default     = null
}

variable "allowed_emails" {
  description = "Email addresses allowed to sign in. Other addresses cannot sign up or sign in."
  type        = list(string)

  validation {
    condition     = length(var.allowed_emails) > 0
    error_message = "Specify at least one sign-in email in allowed_emails."
  }

  validation {
    condition     = alltrue([for e in var.allowed_emails : can(regex("^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$", e))])
    error_message = "Enter a valid email address in allowed_emails (for example, name@example.ac.jp)."
  }

  validation {
    condition     = alltrue([for e in var.allowed_emails : !endswith(lower(e), "@example.com")])
    error_message = "Replace the example address (@example.com) in allowed_emails with your own address."
  }

  validation {
    condition     = length(distinct([for e in var.allowed_emails : lower(e)])) == length(var.allowed_emails)
    error_message = "Remove the duplicate email addresses from allowed_emails."
  }
}

variable "project_name" {
  description = "Project name used for resource name prefixes and tags (lowercase ASCII letters, digits and hyphens)"
  type        = string
  default     = "simplechat"

  validation {
    condition     = can(regex("^[a-z0-9-]{3,20}$", var.project_name))
    error_message = "Use 3 to 20 lowercase letters, digits or hyphens for project_name."
  }
}

variable "model_id" {
  description = "Bedrock model ID invoked by Lambda (inference profile ID)"
  type        = string
  default     = "us.amazon.nova-lite-v1:0"
}

# Temporary for Lecture 07. Do not use for the final project.
# The shared role is removed after the homework deadline.
variable "shared_bedrock_role_arn" {
  description = "Shared Bedrock role Lambda uses when Bedrock is unavailable in this account (empty disables it)"
  type        = string
  default     = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
}

variable "lambda_timeout_seconds" {
  description = "Chat Lambda timeout in seconds"
  type        = number
  default     = 30
}

variable "log_retention_days" {
  description = "Retention period of the Lambda logs in CloudWatch Logs, in days"
  type        = number
  default     = 7
}
