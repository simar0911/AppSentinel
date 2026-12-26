
def monitor_services(logs):
    lines = logs.splitlines() if isinstance(logs, str) else logs

    service_keywords = {
        "Authentication Service": ["auth", "login", "authentication"],
        "Database Service": ["database", "db", "sql"],
        "API Service": ["api", "endpoint", "request"],
        "Payment Service": ["payment", "transaction", "checkout"],
        "User Service": ["user service", "user profile", "profile"],
    }

    service_reports = []

    for service, keywords in service_keywords.items():
        matching_lines = [
            line for line in lines
            if any(keyword in line.lower() for keyword in keywords)
        ]

        error_count = sum(
            1 for line in matching_lines
            if "error" in line.lower()
        )

        warning_count = sum(
            1 for line in matching_lines
            if "warning" in line.lower()
        )

        if error_count > 0:
            status = "CRITICAL"
        elif warning_count > 0:
            status = "WARNING"
        elif matching_lines:
            status = "HEALTHY"
        else:
            status = "NO_DATA"

        service_reports.append({
            "service_name": service,
            "total_events": len(matching_lines),
            "error_count": error_count,
            "warning_count": warning_count,
            "service_status": status
        })

    return {
        "total_services_monitored": len(service_reports),
        "services_with_data": sum(
            1 for service in service_reports
            if service["service_status"] != "NO_DATA"
        ),
        "service_reports": service_reports
    }
