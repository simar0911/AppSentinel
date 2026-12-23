
from collections import Counter


def detect_repeated_errors(errors):

    if not errors:
        return []

    error_counts = Counter(errors)

    repeated_errors = []

    for error, count in error_counts.items():

        if count > 1:
            repeated_errors.append({
                "error": error,
                "occurrences": count,
                "severity": "HIGH",
                "insight": (
                    "This error occurred multiple times "
                    "and may indicate a recurring application issue."
                )
            })

    return repeated_errors
