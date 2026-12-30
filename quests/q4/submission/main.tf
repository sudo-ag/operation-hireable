# Quest q4 - secure-by-default Terraform.
# The grader runs tfsec and requires ZERO high/critical findings.
# Starter below is INTENTIONALLY mostly-correct - tighten it until tfsec is clean.

resource "aws_s3_bucket" "company_data" {
  bucket = "company-data-sudo-demo"
}

resource "aws_s3_bucket_public_access_block" "company_data" {
  bucket                  = aws_s3_bucket.company_data.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "company_data" {
  bucket = aws_s3_bucket.company_data.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "aws:kms"
    }
  }
}

# TODO: add a least-privilege IAM policy (no "*" actions on "*" resources)
# TODO: add a security group that never uses 0.0.0.0/0 on sensitive ports
