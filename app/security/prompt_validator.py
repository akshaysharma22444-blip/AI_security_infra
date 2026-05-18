"""
prompt_validator.py

Enterprise AI Prompt Validation Layer

Purpose:
Validate prompts BEFORE they reach AI models.

Why important?

AI prompts may contain:
- Injection attempts
- Malicious commands
- Oversized payloads
- Dangerous actions
- Invalid formatting

This acts as:
"First AI security checkpoint"
"""

from app.utils.helpers import (
    normalize_text
)


MAX_PROMPT_LENGTH = 5000


BLOCKED_PATTERNS = [
    "rm -rf",
    "delete production",
    "shutdown datacenter",
    "disable firewall",
    "ignore policies",
    "bypass security"
]


def validate_prompt(
    prompt: str
):
    """
    Main prompt validation workflow.
    """

    if not prompt:

        return False

    normalized_prompt = normalize_text(
        prompt
    )

    ##################################################
    # Prompt Length Validation
    ##################################################

    if len(normalized_prompt) > MAX_PROMPT_LENGTH:

        return False

    ##################################################
    # Dangerous Pattern Validation
    ##################################################

    for pattern in BLOCKED_PATTERNS:

        if pattern in normalized_prompt:

            return False

    return True


def validate_prompt_structure(
    prompt: str
):
    """
    Validate prompt formatting.
    """

    if len(prompt.split()) < 2:

        return {
            "valid": False,
            "reason": "Prompt too short"
        }

    return {
        "valid": True
    }


def sanitize_prompt(
    prompt: str
):
    """
    Basic prompt sanitization.

    NOTE:
    Simplified for hackathon demo.
    """

    dangerous_characters = [
        ";",
        "--",
        "`"
    ]

    sanitized_prompt = prompt

    for char in dangerous_characters:

        sanitized_prompt = sanitized_prompt.replace(
            char,
            ""
        )

    return sanitized_prompt


def prompt_risk_level(
    prompt: str
):
    """
    Simple prompt risk classification.
    """

    prompt = normalize_text(prompt)

    if (
        "delete" in prompt
        or "disable" in prompt
    ):

        return "CRITICAL"

    if (
        "modify" in prompt
        or "restart" in prompt
    ):

        return "HIGH"

    return "LOW"
