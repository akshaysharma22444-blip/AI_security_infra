"""
helpers.py

Shared helper utilities used across
the SentinelAI platform.

Purpose:
Provide reusable helper functions for:
- Timestamp generation
- Formatting
- Data normalization
- Utility workflows

Why important?

Enterprise applications avoid:
- Duplicate utility code
- Repeated logic
- Inconsistent formatting
"""

from datetime import datetime

import uuid


def current_timestamp():
    """
    Returns current timestamp.

    Used for:
    - Audit logs
    - Security events
    - Workflow tracking
    """

    return str(datetime.now())


def generate_incident_id():
    """
    Generate enterprise incident ID.

    Example:
    INC-84d91f
    """

    unique_id = str(uuid.uuid4())[:6]

    return f"INC-{unique_id}"


def normalize_text(text: str):
    """
    Normalize text input.

    Used for:
    - Prompt inspection
    - Policy evaluation
    - AI preprocessing
    """

    return text.lower().strip()


def format_api_response(
    status: str,
    message: str,
    data=None
):
    """
    Standard enterprise API response.

    Keeps APIs consistent.
    """

    return {
        "timestamp": current_timestamp(),
        "status": status,
        "message": message,
        "data": data
    }


def calculate_risk_score(
    severity: str
):
    """
    Convert severity into numeric score.

    Useful for:
    - Dashboards
    - Governance scoring
    - Security metrics
    """

    scores = {
        "LOW": 20,
        "MEDIUM": 50,
        "HIGH": 80,
        "CRITICAL": 95
    }

    return scores.get(
        severity.upper(),
        0
    )


def sanitize_prompt(
    prompt: str
):
    """
    Simple prompt sanitization.

    Prevents:
    - Dangerous characters
    - Basic injection attempts

    NOTE:
    Real enterprise deployments would use:
    - Advanced sanitization
    - Security scanning
    - Prompt firewalls
    """

    dangerous_patterns = [
        ";",
        "--",
        "rm -rf",
        "DROP TABLE"
    ]

    sanitized = prompt

    for pattern in dangerous_patterns:

        sanitized = sanitized.replace(
            pattern,
            ""
        )

    return sanitized
