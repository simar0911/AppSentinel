
def prioritize_incidents(incident_reports):
    prioritized_incidents = []

    for report in incident_reports:
        incident_type = report.get("incident_type", "GENERAL")
        severity = report.get("severity", "MEDIUM")
        error_count = report.get("error_count", 0)
        incident_id = report.get("incident_id", "UNKNOWN")

        impact_scores = {
            "DATABASE": 30,
            "MEMORY": 25,
            "TIMEOUT": 20,
            "API": 15,
            "GENERAL": 10
        }

        score = impact_scores.get(incident_type, 10)

        score += min(error_count * 5, 25)

        if severity == "HIGH":
            score += 30
        elif severity == "MEDIUM":
            score += 15

        if score >= 70:
            priority = "CRITICAL"
            recommendation = "Investigate and resolve immediately."
        elif score >= 45:
            priority = "HIGH"
            recommendation = "Investigate this incident urgently."
        elif score >= 25:
            priority = "MEDIUM"
            recommendation = "Schedule investigation soon."
        else:
            priority = "LOW"
            recommendation = "Continue monitoring this incident."

        prioritized_incidents.append({
            "incident_id": incident_id,
            "incident_type": incident_type,
            "impact_score": score,
            "priority": priority,
            "recommendation": recommendation
        })

    prioritized_incidents.sort(
        key=lambda item: item["impact_score"],
        reverse=True
    )

    return {
        "total_prioritized_incidents": len(prioritized_incidents),
        "prioritized_incidents": prioritized_incidents,
        "highest_priority": (
            prioritized_incidents[0]["priority"]
            if prioritized_incidents else "NONE"
        )
    }
