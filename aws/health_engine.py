
def calculate_application_health(
    error_count,
    warning_count,
    total_incidents,
    high_severity_incidents
):

    score = 100

    # Deduct points for application errors
    score -= error_count * 10

    # Deduct points for warnings
    score -= warning_count * 5

    # Deduct points for detected incidents
    score -= total_incidents * 10

    # Apply additional penalty for high-severity incidents
    score -= high_severity_incidents * 15

    # Keep score within 0–100
    score = max(0, min(100, score))

    # Classify application health
    if score >= 80:
        status = "HEALTHY"
        message = "Application is operating normally."

    elif score >= 50:
        status = "WARNING"
        message = "Application requires attention."

    else:
        status = "CRITICAL"
        message = "Application requires immediate investigation."

    return {
        "health_score": score,
        "health_status": status,
        "health_message": message
    }
