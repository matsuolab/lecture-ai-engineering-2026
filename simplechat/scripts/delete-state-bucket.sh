#!/usr/bin/env bash
# ------------------------------------------------------------
# Delete the S3 bucket used for Terraform state when cleaning up after the exercise.
#
# Usage (run from the repository root):
#   ./scripts/delete-state-bucket.sh
#
# - Run terraform destroy first.
#   The script exits without deleting anything if state still tracks resources.
# - All versions in the bucket are deleted permanently.
# ------------------------------------------------------------
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TF_DIR="${SCRIPT_DIR}/../terraform"

REGION="${AWS_REGION:-us-east-1}"
ACCOUNT_ID="$(aws sts get-caller-identity --query Account --output text)"
BUCKET="${STATE_BUCKET:-simplechat-tfstate-${ACCOUNT_ID}-${REGION}}"

echo "AWS account : ${ACCOUNT_ID}"
echo "State bucket : ${BUCKET}"
echo

if ! aws s3api head-bucket --bucket "${BUCKET}" --expected-bucket-owner "${ACCOUNT_ID}" >/dev/null 2>&1; then
  echo "The bucket was not found. There is nothing to remove."
  exit 0
fi

# Check whether state still tracks any resources.
if [ -z "${SKIP_STATE_CHECK:-}" ]; then
  REMAINING="$(terraform -chdir="${TF_DIR}" state list 2>/dev/null || echo "__ERROR__")"
  if [ "${REMAINING}" = "__ERROR__" ]; then
    echo "Could not run terraform state list."
    echo "Run terraform init -backend-config=backend.hcl in the terraform directory and try again."
    exit 1
  fi
  if [ -n "${REMAINING}" ]; then
    echo "State still contains resources. Run terraform destroy first:"
    echo "${REMAINING}"
    exit 1
  fi
  echo "State contains no managed resources."
fi

read -r -p "Enter the bucket name to delete it: " ANSWER
if [ "${ANSWER}" != "${BUCKET}" ]; then
  echo "Cancelled because the name did not match."
  exit 1
fi

# Delete all versions and delete markers, then delete the bucket.
for KIND in Versions DeleteMarkers; do
  while :; do
    COUNT="$(aws s3api list-object-versions --bucket "${BUCKET}" --max-items 500 \
      --query "length(${KIND} || \`[]\`)" --output text)"
    [ "${COUNT}" = "0" ] && break
    aws s3api delete-objects --bucket "${BUCKET}" --delete "$(aws s3api list-object-versions \
      --bucket "${BUCKET}" --max-items 500 \
      --query "{Objects: ${KIND}[].{Key: Key, VersionId: VersionId}, Quiet: \`true\`}" --output json)" >/dev/null
    echo "${KIND}: Deleted ${COUNT} items."
  done
done

aws s3api delete-bucket --bucket "${BUCKET}" --region "${REGION}"
rm -f "${TF_DIR}/backend.hcl"
echo "Deleted bucket ${BUCKET}."
