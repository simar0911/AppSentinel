
from collections import defaultdict


def correlate_incidents(errors):

    incidents = defaultdict(list)

    for error in errors:
        message = error.lower()

        if "database" in message or "connection" in message:
            category = "DATABASE"

        elif "memory" in message:
            category = "MEMORY"

        elif "timeout" in message:
            category = "TIMEOUT"

        elif "api" in message:
            category = "API"

        else:
            category = "GENERAL"

        incidents[category].append(error)

    reports = []

    for category, related_errors in incidents.items():

        reports.append({
            "incident_type": category,
            "error_count": len(related_errors),
            "related_errors": related_errors,
            "severity": (
                "HIGH" if len(related_errors) > 1 else "MEDIUM"
            )
        })

    return reports
