
def generate_alerts(incident_reports):

    alerts = []

    for report in incident_reports:

        severity = report.get("severity", "MEDIUM")
        incident_type = report.get("incident_type", "GENERAL")
        incident_id = report.get("incident_id", "UNKNOWN")
        summary = report.get("summary", "Application issue detected.")

        # Determine alert priority
        if severity == "HIGH":
            priority = "CRITICAL"
            action = "Immediate attention required."

        elif severity == "MEDIUM":
            priority = "WARNING"
            action = "Investigate this issue soon."

        else:
            priority = "INFO"
            action = "Monitor this incident."

        alert = {
            "alert_id": f"ALERT-{incident_id}",
            "incident_id": incident_id,
            "incident_type": incident_type,
            "priority": priority,
            "severity": severity,
            "message": summary,
            "recommended_actions": report.get(
                "recommended_actions", []
            ),
            "action_required": action
        }

        alerts.append(alert)

    return alerts
