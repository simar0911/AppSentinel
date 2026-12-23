
from uuid import uuid4


def generate_incident_reports(incidents):

    reports = []

    recommendation_map = {
        "DATABASE": [
            "Check database server availability.",
            "Verify database connection settings.",
            "Review network connectivity and connection limits."
        ],

        "MEMORY": [
            "Check current memory utilization.",
            "Identify memory-intensive processes.",
            "Review memory allocation settings."
        ],

        "TIMEOUT": [
            "Review service response times.",
            "Check network latency.",
            "Investigate server resource utilization."
        ],

        "API": [
            "Inspect API response times.",
            "Check endpoint availability.",
            "Review server-side API errors."
        ],

        "GENERAL": [
            "Review application logs.",
            "Investigate the underlying error.",
            "Check application health."
        ]
    }

    impact_map = {
        "DATABASE": "Application may experience database connectivity failures.",
        "MEMORY": "Application performance may decrease due to memory pressure.",
        "TIMEOUT": "Requests may take too long or fail to complete.",
        "API": "Application services may become slow or unavailable.",
        "GENERAL": "Application functionality may be affected."
    }

    for incident in incidents:

        category = incident.get("incident_type", "GENERAL")
        related_errors = incident.get("related_errors", [])

        report = {
            "incident_id": f"AS-{uuid4().hex[:8].upper()}",
            "incident_type": category,
            "summary": (
                f"{category.title()} incident detected with "
                f"{len(related_errors)} related error(s)."
            ),
            "impact": impact_map.get(
                category, impact_map["GENERAL"]
            ),
            "severity": incident.get("severity", "MEDIUM"),
            "error_count": len(related_errors),
            "related_errors": related_errors,
            "recommended_actions": recommendation_map.get(
                category, recommendation_map["GENERAL"]
            )
        }

        reports.append(report)

    return reports
