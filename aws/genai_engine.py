
import json
from typing import Any
from bedrock_engine import get_bedrock_config, validate_bedrock_config


SYSTEM_PROMPT = """
You are AppSentinel AI, an enterprise application reliability assistant.

Your responsibilities:
1. Explain application incidents using the supplied evidence.
2. Identify plausible root causes without inventing facts.
3. Explain potential service impact.
4. Recommend safe and practical recovery steps.
5. Prioritize recommendations by severity.

Rules:
- Use only the supplied application data.
- Clearly distinguish confirmed facts from hypotheses.
- Never claim an action has been executed.
- Never execute recovery operations.
- Require human approval for operational changes.
- Return valid JSON only.
"""


def prepare_incident_context(analysis: dict[str, Any]) -> dict[str, Any]:
    """Extract relevant backend analysis for the GenAI layer."""

    return {
        "application": analysis.get("application", "Unknown"),
        "status": analysis.get("status", "UNKNOWN"),
        "error_count": analysis.get("error_count", 0),
        "warning_count": analysis.get("warning_count", 0),
        "root_cause_analysis": analysis.get("root_cause_analysis", []),
        "incidents": analysis.get("incidents", []),
        "application_health": analysis.get("application_health", {}),
        "blast_radius_analysis": analysis.get("blast_radius_analysis", {}),
        "recovery_plans": analysis.get("recovery_plans", []),
        "reliability_report": analysis.get("reliability_report", {}),
    }


def build_incident_prompt(analysis: dict[str, Any]) -> str:
    """Prepare a structured prompt for a future foundation model."""

    context = prepare_incident_context(analysis)

    prompt = {
        "task": "Analyze the application incident and generate actionable intelligence.",
        "required_output": {
            "incident_summary": "string",
            "likely_root_cause": "string",
            "evidence": ["string"],
            "potential_impact": "string",
            "recommended_actions": [
                {
                    "action": "string",
                    "priority": "CRITICAL | HIGH | MEDIUM | LOW",
                    "requires_approval": True
                }
            ],
            "confidence": "LOW | MEDIUM | HIGH",
            "limitations": ["string"]
        },
        "application_context": context
    }

    return json.dumps(prompt, indent=2, default=str)


def build_model_request(analysis: dict[str, Any]) -> dict[str, Any]:
    """Prepare a request using centralized Bedrock configuration."""

    config = get_bedrock_config()
    validation = validate_bedrock_config()

    return {
        "system_prompt": SYSTEM_PROMPT.strip(),
        "user_prompt": build_incident_prompt(analysis),
        "model_provider": config["provider"],
        "model_id": config["model_id"],
        "region": config["region"],
        "max_tokens": config["max_tokens"],
        "temperature": config["temperature"],
        "mode": "preparation_only",
        "genai_status": (
            "READY_FOR_MODEL_INTEGRATION"
            if validation["valid"]
            else "CONFIGURATION_ERROR"
        ),
        "model_invocation_enabled": config["model_invocation_enabled"]
    }
