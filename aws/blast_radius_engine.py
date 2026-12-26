
def analyze_blast_radius(dependency_analysis, incident_prioritization):
    blast_radius_reports = []

    priority_lookup = {}

    for item in incident_prioritization.get(
        "prioritized_incidents", []
    ):
        priority_lookup[item.get("incident_id")] = item.get(
            "priority", "LOW"
        )

    for finding in dependency_analysis.get(
        "dependency_findings", []
    ):
        incident_id = finding.get("incident_id", "UNKNOWN")

        affected_components = finding.get(
            "potentially_affected_components", []
        )

        affected_count = len(affected_components)

        priority = priority_lookup.get(incident_id, "LOW")

        impact_score = affected_count * 15

        if priority == "CRITICAL":
            impact_score += 40
        elif priority == "HIGH":
            impact_score += 25
        elif priority == "MEDIUM":
            impact_score += 15

        if impact_score >= 70:
            impact_level = "SEVERE"
        elif impact_score >= 45:
            impact_level = "HIGH"
        elif impact_score >= 25:
            impact_level = "MODERATE"
        else:
            impact_level = "LOW"

        blast_radius_reports.append({
            "incident_id": incident_id,
            "affected_component": finding.get(
                "affected_component", "Unknown"
            ),
            "affected_components": affected_components,
            "affected_component_count": affected_count,
            "incident_priority": priority,
            "blast_radius_score": min(impact_score, 100),
            "blast_radius_level": impact_level,
            "impact_summary": (
                f"This incident may affect {affected_count} "
                "application components."
            )
        })

    return {
        "total_blast_radius_reports": len(blast_radius_reports),
        "blast_radius_reports": blast_radius_reports
    }
