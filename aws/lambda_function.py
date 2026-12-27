
import json
import boto3
import base64
from urllib.parse import unquote_plus
from root_cause_engine import analyze_root_cause
from insights_engine import detect_repeated_errors
from incident_engine import correlate_incidents
from incident_report_engine import generate_incident_reports
from health_engine import calculate_application_health
from alert_engine import generate_alerts
from performance_engine import analyze_performance
from prediction_engine import predict_failures
from recovery_engine import generate_recovery_plans
from reliability_engine import generate_reliability_report
from priority_engine import prioritize_incidents
from dependency_engine import analyze_dependencies
from blast_radius_engine import analyze_blast_radius
from service_monitor_engine import monitor_services
from observability_engine import generate_observability_report
from incident_trend_engine import analyze_incident_trends
from genai_engine import build_model_request

s3 = boto3.client("s3")


def analyze_logs(logs):
    lines = logs.splitlines()

    errors = [line for line in lines if "ERROR" in line.upper()]
    warnings = [line for line in lines if "WARNING" in line.upper()]

    if errors:
        status = "CRITICAL"
    elif warnings:
        status = "WARNING"
    else:
        status = "HEALTHY"

    findings = analyze_root_cause(errors, warnings)
    repeated_errors = detect_repeated_errors(errors)
    incidents = correlate_incidents(errors)
    incident_trends = analyze_incident_trends(incidents)
    incident_reports = generate_incident_reports(incidents)
    recovery_plans = generate_recovery_plans(incident_reports)
    incident_prioritization = prioritize_incidents(incident_reports)
    dependency_analysis = analyze_dependencies(incident_reports)
    blast_radius_analysis = analyze_blast_radius(
    dependency_analysis,
    incident_prioritization
    )
    alerts = generate_alerts(incident_reports)
    performance_analysis = analyze_performance(logs)
    failure_predictions = predict_failures(errors, warnings)
    service_monitoring = monitor_services(logs)
    high_severity_incidents = sum(
        1 for incident in incidents
        if incident.get("severity") == "HIGH"
    )

    health = calculate_application_health(
        error_count=len(errors),
        warning_count=len(warnings),
        total_incidents=len(incidents),
        high_severity_incidents=high_severity_incidents
    )

    reliability_report = generate_reliability_report(
        health,
        incidents,
        alerts,
        recovery_plans
    )
    observability_report = generate_observability_report(
    service_monitoring,
    health,
    performance_analysis,
    incidents,
    alerts
    )

    result = {
        "application": "AppSentinel",
        "total_lines": len(lines),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "root_cause_analysis": findings,
        "repeated_errors": repeated_errors,
        "incidents": incidents,
        "incident_trends": incident_trends,
        "incident_reports": incident_reports,
        "recovery_plans": recovery_plans,
        "incident_prioritization": incident_prioritization,
        "dependency_analysis": dependency_analysis,
        "blast_radius_analysis": blast_radius_analysis,
        "application_health": health,
        "alerts": alerts,
        "performance_analysis": performance_analysis,
        "failure_predictions": failure_predictions,
        "service_monitoring": service_monitoring,
        "observability_report": observability_report,
        "reliability_report": reliability_report
    }

    result["genai_request"] = build_model_request(result)

    return result


def lambda_handler(event, context):

    # HTTP API request
    if "requestContext" in event:

        body = event.get("body") or "{}"

        if event.get("isBase64Encoded"):
            body = base64.b64decode(body).decode("utf-8")

        data = json.loads(body)
        logs = data.get("logs", "")

        result = analyze_logs(logs)

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(result)
        }

    # S3 upload event
    for record in event.get("Records", []):

        bucket = record["s3"]["bucket"]["name"]
        key = unquote_plus(record["s3"]["object"]["key"])

        response = s3.get_object(Bucket=bucket, Key=key)
        logs = response["Body"].read().decode("utf-8")

        result = analyze_logs(logs)
        result["bucket"] = bucket
        result["file"] = key

        print(json.dumps(result))

    return {
        "statusCode": 200,
        "body": "Log analysis completed"
    }
