# AppSentinel

**AI-Powered Application Monitoring and Intelligent Log Analysis Platform**

AppSentinel is a cloud-based application monitoring project designed to analyze application logs, identify errors and warnings, and provide insights into application health.

## Current Features

- Automated log file ingestion using Amazon S3.
- Event-driven log processing using AWS Lambda.
- Detection of ERROR and WARNING messages.
- Application health classification: HEALTHY, WARNING, or CRITICAL.
- Execution monitoring through Amazon CloudWatch.
- HTTP API integration using Amazon API Gateway.
- POST /analyze endpoint for on-demand log analysis.
- JSON-based analysis responses.
- Shared log analysis logic for S3 and HTTP requests.

## AWS Architecture
                  Application
                       |
              +--------+--------+
              |                 |
          Amazon S3        API Gateway
              |             POST /analyze
              |                 |
              +--------+--------+
                       |
                  AWS Lambda
                       |
                  Log Analysis
                       |
                JSON Response /
                CloudWatch Logs

## Technology Stack

- **Cloud:** Amazon Web Services (AWS)
- **Storage:** Amazon S3
- **Compute:** AWS Lambda
- **Monitoring:** Amazon CloudWatch
- **Language:** Python
- **Version Control:** Git and GitHub

## Project Status

**Phase 1: Completed**
- AWS account and security setup
- S3 bucket configuration
- IAM roles and permissions
- Lambda log analyzer
- Automated S3 event trigger
- CloudWatch execution verification
- API Gateway HTTP API creation
- POST /analyze route configuration
- Lambda integration with API Gateway
- Successful live HTTP API testing

**Upcoming Development**
- API Gateway integration
- Intelligent issue analysis
- AI-powered recommendations
- Human-approved remediation workflows

## Project Goal

To develop an enterprise-oriented application monitoring platform that helps identify application issues, understand their causes, and recommend improvements with human approval before corrective actions.

---

*AppSentinel — Building smarter and more reliable applications.*