
def generate_recovery_plans(incident_reports):
    recovery_plans = []

    recovery_strategies = {
        "DATABASE": [
            "Check whether the database server is available.",
            "Verify database connection settings and credentials.",
            "Test network connectivity between the application and database.",
            "Review database connection limits and recent failures."
        ],
        "MEMORY": [
            "Inspect current memory utilization.",
            "Identify processes consuming excessive memory.",
            "Review memory allocation and resource limits.",
            "Safely release unused resources after investigation."
        ],
        "TIMEOUT": [
            "Identify the service or dependency causing delays.",
            "Inspect network latency and server response times.",
            "Review timeout configurations.",
            "Consider retry mechanisms with appropriate backoff."
        ],
        "API": [
            "Verify the affected API endpoint is available.",
            "Review API error rates and response times.",
            "Inspect recent application changes or deployments.",
            "Check dependent services for failures."
        ],
        "GENERAL": [
            "Inspect application logs for related errors.",
            "Identify the component responsible for the failure.",
            "Check application and infrastructure health.",
            "Escalate the issue if the root cause remains unclear."
        ]
    }

    for report in incident_reports:
        incident_type = report.get("incident_type", "GENERAL")
        severity = report.get("severity", "MEDIUM")
        incident_id = report.get("incident_id", "UNKNOWN")

        steps = recovery_strategies.get(
            incident_type,
            recovery_strategies["GENERAL"]
        )

        if severity == "HIGH":
            priority = "CRITICAL"
        elif severity == "MEDIUM":
            priority = "HIGH"
        else:
            priority = "NORMAL"

        recovery_plans.append({
            "recovery_id": f"REC-{incident_id}",
            "incident_id": incident_id,
            "incident_type": incident_type,
            "recovery_priority": priority,
            "recovery_status": "RECOMMENDED",
            "recovery_strategy": (
                f"Recommended recovery for {incident_type} incident."
            ),
            "recovery_steps": steps,
            "safety_note": (
                "Manual approval is required before performing "
                "any recovery action."
            )
        })

    return recovery_plans
