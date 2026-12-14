# ------------------------------------------------------------
# Authentication: Amazon Cognito user pool
# ------------------------------------------------------------
resource "aws_cognito_user_pool" "chatbot" {
  name = "${var.project_name}-user-pool"

  # Use email addresses for sign-in.
  username_attributes      = ["email"]
  auto_verified_attributes = ["email"]

  # Disable self-registration.
  # Create users via aws_cognito_user only for addresses in allowed_emails.
  admin_create_user_config {
    allow_admin_create_user_only = true

    # Invitation email (temporary passwords expire after seven days by default)
    invite_message_template {
      email_subject = "simplechat: temporary password"
      email_message = "Your username is {username} and temporary password is {####}"
      sms_message   = "Your username is {username} and temporary password is {####}"
    }
  }

  password_policy {
    minimum_length    = 8
    require_lowercase = true
    require_uppercase = true
    require_numbers   = true
    require_symbols   = false
  }

  # When the email address used as the sign-in name changes,
  # keep the old address active until the new one is verified.
  user_attribute_update_settings {
    attributes_require_verification_before_update = ["email"]
  }

  account_recovery_setting {
    recovery_mechanism {
      name     = "verified_email"
      priority = 1
    }
  }

  verification_message_template {
    default_email_option = "CONFIRM_WITH_CODE"
    email_subject        = "Verify your new account"
    email_message        = "The verification code to your new account is {####}"
  }

  schema {
    name                = "email"
    attribute_data_type = "String"
    required            = true
    mutable             = true

    string_attribute_constraints {
      min_length = 0
      max_length = 2048
    }
  }
}

# Users allowed to sign in (allowed_emails in terraform.tfvars)
# Cognito sends the new user an invitation with a temporary password.
# The user sets a new password at first sign-in.
# Keep passwords out of Terraform because they would be stored in plaintext in state.
resource "aws_cognito_user" "allowed" {
  count = length(var.allowed_emails)

  user_pool_id             = aws_cognito_user_pool.chatbot.id
  username                 = var.allowed_emails[count.index]
  desired_delivery_mediums = ["EMAIL"]

  attributes = {
    email          = var.allowed_emails[count.index]
    email_verified = true
  }
}

resource "aws_cognito_user_pool_client" "chatbot" {
  name         = "${var.project_name}-client"
  user_pool_id = aws_cognito_user_pool.chatbot.id

  generate_secret = false # Browser clients (SPAs) do not use a client secret.

  # The frontend signs in using Amplify and SRP.
  # Leave direct password authentication (USER_PASSWORD_AUTH) disabled.
  # The Cognito Hosted UI and OAuth are not used.
  explicit_auth_flows = [
    "ALLOW_USER_SRP_AUTH",
    "ALLOW_REFRESH_TOKEN_AUTH",
  ]
  supported_identity_providers = ["COGNITO"]

  # Do not reveal whether a user exists when sign-in fails.
  # This keeps outsiders from checking which email addresses are registered.
  prevent_user_existence_errors = "ENABLED"

  # Cognito requires the email attribute. Keep it in the writable attributes.
  # user_attribute_update_settings controls changes to this attribute.
  read_attributes  = ["email", "email_verified", "name", "phone_number"]
  write_attributes = ["email", "name", "phone_number"]
}
