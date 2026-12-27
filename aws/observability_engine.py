
def generate_observability_report(
    service_monitoring,
    application_health,
    performance_analysis,
    incidents,
    alerts
):
    service_reports = service_monitoring.get(
        "service_reports", []
    )

    total_services = len(service_reports)

    healthy_services = sum(
        1 for service in service_reports
        if service.get("service_status") == "HEALTHY"
    )

    warning_services = sum(
        1 for service in service_reports
        if service.get("service_status") == "WARNING"
    )

    critical_services = sum(
        1 for service in service_reports
        if service.get("service_status") == "CRITICAL"
    )

    services_without_data = sum(
        1 for service in service_reports
        if service.get("service_status") == "NO_DATA"
    )

    health_score = application_health.get(
        "health_score", 0
    )

    performance_status = performance_analysis.get(
        "performance_status", "INSUFFICIENT_DATA"
    )

    if critical_services > 0 or health_score < 50:
        overall_status = "CRITICAL"
    elif (
        warning_services > 0
        or performance_status == "WARNING"
        or health_score < 80
    ):
        overall_status = "WARNING"
    else:
        overall_status = "HEALTHY"

    return {
        "overall_status": overall_status,
        "service_summary": {
            "total_services": total_services,
            "healthy_services": healthy_services,
            "warning_services": warning_services,
            "critical_services": critical_services,
            "services_without_data": services_without_data
        },
        "application_health_score": health_score,
        "performance_status": performance_status,
        "total_incidents": len(incidents),
        "total_alerts": len(alerts),
        "observability_message": (
            "Consolidated application observability report generated."
        )
    }
