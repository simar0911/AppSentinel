# AppSentinel — AWS Setup

## 1. AWS Region

- Region: Asia Pacific (Mumbai)
- Region Code: `ap-south-1`

## 2. Amazon S3

- Service: Amazon S3
- Bucket: `appsentinel-cloud-logs-2026-1305`
- Purpose: Store application log files.
- Block Public Access: Enabled
- Event notification: Object creation events
- Event filter: `.log`

## 3. AWS IAM

### IAM Role
`AppSentinel-S3-ReadRole`

### Permissions
- `AppSentinelS3ReadOnlyPolicy`
- `AWSLambdaBasicExecutionRole`

The custom policy allows the Lambda function to list the designated bucket and read its objects. The basic execution policy enables CloudWatch logging.

## 4. AWS Lambda

- Function: `AppSentinelLogAnalyzer`
- Runtime: Python
- Trigger: Amazon S3
- Purpose: Read uploaded log files and identify errors and warnings.

## 5. Amazon CloudWatch

CloudWatch collects Lambda execution logs, including the JSON analysis output.

## 6. Verified Test

A test log containing five lines was uploaded.

Expected analysis:
- Total lines: 5
- Errors: 1
- Warnings: 1
- Application status: `CRITICAL`

The automatic S3-to-Lambda execution was verified through CloudWatch.

## 7. Security Notes

- S3 Block Public Access remains enabled.
- Lambda uses an IAM execution role.
- No AWS access keys or secret credentials are stored in this repository.
- The Lambda function reads logs without writing back to the triggering bucket.
