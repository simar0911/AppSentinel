
def analyze_dependencies(incident_reports):

    dependency_map = {
        "DATABASE": {
            "component": "Database",
            "depends_on": ["Application Server", "Database Network"],
            "affected_components": [
                "Authentication Service",
                "User Service",
                "Transaction Service"
            ]
        },
        "MEMORY": {
            "component": "Application Server",
            "depends_on": ["Compute Resources"],
            "affected_components": [
                "API Service",
                "Background Processing"
            ]
        },
        "TIMEOUT": {
            "component": "External Service",
            "depends_on": ["Network", "External API"],
            "affected_components": [
                "Request Processing",
                "API Gateway"
            ]
        },
        "API": {
            "component": "API Service",
            "depends_on": ["Application Server", "Network"],
            "affected_components": [
                "Frontend Application",
                "Client Requests"
            ]
        },
        "GENERAL": {
            "component": "Unknown Component",
            "depends_on": ["Unknown Dependency"],
            "affected_components": [
                "Application Services"
            ]
        }
    }

    dependency_findings = []

    for report in incident_reports:
        incident_type = report.get("incident_type", "GENERAL")
        incident_id = report.get("incident_id", "UNKNOWN")

        dependency = dependency_map.get(
            incident_type,
            dependency_map["GENERAL"]
        )

        dependency_findings.append({
            "incident_id": incident_id,
            "incident_type": incident_type,
            "affected_component": dependency["component"],
            "dependencies": dependency["depends_on"],
            "potentially_affected_components": (
                dependency["affected_components"]
            ),
            "impact_assessment": (
                f"{dependency['component']} failure may affect "
                f"{len(dependency['affected_components'])} "
                "application components."
            )
        })

    return {
        "total_dependency_findings": len(dependency_findings),
        "dependency_findings": dependency_findings
    }
