# Pin Terraform and the providers it uses to manage cloud resources.
# Selected provider versions are recorded in .terraform.lock.hcl and shared through Git.
terraform {
  required_version = ">= 1.10.0, < 2.0.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.73"
    }
    archive = {
      source  = "hashicorp/archive"
      version = "~> 2.8"
    }
  }

  # State records how the configuration maps to real resources and is stored
  # in your AWS account's S3 bucket. It survives Codespace deletion.
  # Set the bucket and other values in backend.hcl, then load it as follows:
  #   terraform init -backend-config=backend.hcl
  # scripts/setup-state-bucket.sh creates backend.hcl.
  # use_lockfile = true uses an S3 lock file to prevent concurrent operations.
  backend "s3" {}
}
