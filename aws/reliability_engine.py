
def generate_reliability_report(
    application_health,
    incidents,
    alerts,
    recovery_plans
):
    critical_incidents = sum(
        1 for incident in incidents
        if incident.get("severity") == "HIGH"
    )

    critical_alerts = sum(
        1 for alert in alerts
        if alert.get("priority") == "CRITICAL"
    )

    pending_recoveries = sum(
        1 for plan in recovery_plans
        if plan.get("recovery_status") == "RECOMMENDED"
    )

    health_score = application_health.get("health_score", 0)

    if health_score >= 80 and critical_incidents == 0:
        reliability_status = "RELIABLE"
    elif health_score >= 50:
        reliability_status = "DEGRADED"
    else:
        reliability_status = "UNRELIABLE"

    return {
        "reliability_status": reliability_status,
        "application_health_score": health_score,
        "total_incidents": len(incidents),
        "critical_incidents": critical_incidents,
        "critical_alerts": critical_alerts,
        "pending_recovery_plans": pending_recoveries,
        "reliability_message": (
            "Application reliability assessment generated successfully."
        )
    }
