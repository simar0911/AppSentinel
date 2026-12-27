import os


BEDROCK_CONFIG = {
    "provider": "amazon_bedrock",
    "model_id": "amazon.nova-micro-v1:0",
    "region": os.getenv("AWS_REGION", "ap-south-1"),
    "max_tokens": 1000,
    "temperature": 0.2,
    "model_invocation_enabled": False
}


def get_bedrock_config():
    """
    Return Bedrock configuration.
    No model invocation happens here.
    """

    return BEDROCK_CONFIG.copy()


def validate_bedrock_config():
    """
    Validate configuration before future model integration.
    """

    config = get_bedrock_config()

    required_fields = [
        "provider",
        "model_id",
        "region",
        "max_tokens",
        "temperature"
    ]

    missing_fields = [
        field for field in required_fields
        if not config.get(field)
    ]

    return {
        "valid": len(missing_fields) == 0,
        "missing_fields": missing_fields,
        "invocation_enabled": config["model_invocation_enabled"]
    }