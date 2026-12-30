# Q04 - Everything Encrypted  

**Act:** II HARDEN | **NIST:** Protect | **XP:** 250 | **Est:** 2-3 hrs | **Difficulty:** Medium

## Mission
Secure-by-default Infrastructure-as-Code. Write Terraform where the insecure option is simply never on. The grader runs tfsec and requires zero high/critical findings.

## Objectives
- [ ] Terraform an S3 bucket: public access blocked, encryption on
- [ ] Security group that never allows 0.0.0.0/0 on sensitive ports
- [ ] Least-privilege IAM policy (no wildcard *:*)
- [ ] Pass tfsec / Checkov clean

## How it's graded
`tfsec` reports **0 high/critical** findings on the Terraform in `submission/`

_Can't auto-prove it? Drop an empty file named `.done` in this quest folder to self-attest._

## Loot
- **Artifact:** repo folder: quests/q4 - Terraform + passing tfsec scan
- **Resume bullet:** Wrote Terraform for AWS with secure defaults (private + encrypted S3, least-privilege IAM) and validated with tfsec/Checkov to zero high findings.
