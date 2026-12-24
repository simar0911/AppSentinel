
from collections import Counter


def predict_failures(errors, warnings):

    predictions = []

    error_counts = Counter(
        error.lower() for error in errors
    )

    warning_counts = Counter(
        warning.lower() for warning in warnings
    )

    # Detect recurring errors
    for error, count in error_counts.items():

        if count >= 3:
            predictions.append({
                "prediction": "Potential Recurring Failure",
                "pattern": error,
                "occurrences": count,
                "risk_level": "HIGH",
                "recommendation": (
                    "Investigate this recurring error "
                    "before it causes further failures."
                )
            })

    # Detect repeated warnings
    for warning, count in warning_counts.items():

        if count >= 3:
            predictions.append({
                "prediction": "Potential Performance Degradation",
                "pattern": warning,
                "occurrences": count,
                "risk_level": "MEDIUM",
                "recommendation": (
                    "Monitor this warning and investigate "
                    "the underlying performance issue."
                )
            })

    # Detect combined warning and error activity
    if len(errors) >= 3 and len(warnings) >= 2:
        predictions.append({
            "prediction": "Possible Application Instability",
            "pattern": "High error and warning activity",
            "occurrences": len(errors) + len(warnings),
            "risk_level": "HIGH",
            "recommendation": (
                "Investigate application stability "
                "and review recent log patterns."
            )
        })

    return {
        "prediction_count": len(predictions),
        "predictions": predictions,
        "prediction_status": (
            "RISK_DETECTED"
            if predictions
            else "NO_SIGNIFICANT_PATTERN"
        )
    }
