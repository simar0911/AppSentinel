
import json
import boto3
from urllib.parse import unquote_plus

s3 = boto3.client("s3")


def lambda_handler(event, context):

    for record in event["Records"]:

        bucket = record["s3"]["bucket"]["name"]
        key = unquote_plus(record["s3"]["object"]["key"])

        response = s3.get_object(
            Bucket=bucket,
            Key=key
        )

        logs = response["Body"].read().decode("utf-8")
        lines = logs.splitlines()

        errors = [
            line for line in lines
            if "ERROR" in line.upper()
        ]

        warnings = [
            line for line in lines
            if "WARNING" in line.upper()
        ]

        if errors:
            status = "CRITICAL"
        elif warnings:
            status = "WARNING"
        else:
            status = "HEALTHY"

        result = {
            "application": "AppSentinel",
            "bucket": bucket,
            "file": key,
            "total_lines": len(lines),
            "error_count": len(errors),
            "warning_count": len(warnings),
            "status": status
        }

        print(json.dumps(result))

    return {
        "statusCode": 200,
        "body": "Log analysis completed"
    }
