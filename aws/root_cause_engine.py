
def analyze_root_cause(errors, warnings):

    findings = []

    for error in errors:
        message = error.lower()

        if "database" in message or "connection" in message:
            findings.append({
                "issue": "Database Connectivity Problem",
                "root_cause": (
                    "The application may be unable "
                    "to establish a database connection."
                ),
                "recommendations": [
                    "Check database server availability.",
                    "Verify database connection settings.",
                    "Check network connectivity.",
                    "Review database connection limits."
                ],
                "priority": "HIGH"
            })

        elif "timeout" in message:
            findings.append({
                "issue": "Request Timeout",
                "root_cause": (
                    "A service may not be responding "
                    "within the expected time."
                ),
                "recommendations": [
                    "Check service response time.",
                    "Review server resource utilization.",
                    "Inspect network latency."
                ],
                "priority": "HIGH"
            })

        elif "memory" in message:
            findings.append({
                "issue": "Memory Resource Problem",
                "root_cause": (
                    "The application may be experiencing "
                    "insufficient memory."
                ),
                "recommendations": [
                    "Check memory utilization.",
                    "Identify memory-intensive processes.",
                    "Review memory allocation."
                ],
                "priority": "HIGH"
            })

    if warnings:
        findings.append({
            "issue": "Application Performance Warning",
            "root_cause": (
                "The application has reported warning-level "
                "events that may affect performance."
            ),
            "recommendations": [
                "Monitor application performance.",
                "Investigate recurring warnings."
            ],
            "priority": "MEDIUM"
        })

    return findings
