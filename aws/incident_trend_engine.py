
from collections import Counter


def analyze_incident_trends(incidents):
    if not incidents:
        return {
            "total_incidents": 0,
            "category_distribution": {},
            "severity_distribution": {},
            "recurring_categories": [],
            "most_frequent_category": None,
            "recommendations": [
                "No incidents available for pattern analysis."
            ]
        }

    category_counts = Counter()
    severity_counts = Counter()

    for incident in incidents:
        category = incident.get("incident_type", "GENERAL")
        severity = incident.get("severity", "UNKNOWN")
        count = incident.get("error_count", 1)

        category_counts[category] += count
        severity_counts[severity] += count

    recurring_categories = [
        {
            "category": category,
            "occurrences": count,
            "insight": (
                f"{category} incidents are recurring "
                "and require investigation."
            )
        }
        for category, count in category_counts.items()
        if count > 1
    ]

    most_frequent_category = (
        category_counts.most_common(1)[0][0]
        if category_counts else None
    )

    recommendations = []

    if recurring_categories:
        recommendations.append(
            "Investigate recurring incident categories "
            "to identify common failure causes."
        )

    if severity_counts.get("HIGH", 0) > 0:
        recommendations.append(
            "Prioritize high-severity incidents for investigation."
        )

    if not recommendations:
        recommendations.append(
            "Continue monitoring application incidents."
        )

    return {
        "total_incidents": sum(category_counts.values()),
        "category_distribution": dict(category_counts),
        "severity_distribution": dict(severity_counts),
        "recurring_categories": recurring_categories,
        "most_frequent_category": most_frequent_category,
        "recommendations": recommendations
    }
