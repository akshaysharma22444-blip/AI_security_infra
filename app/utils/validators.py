"""
validators.py

Shared validation utilities.

Purpose:
Validate:
- Device names
- IP addresses
- Prompts
- Workflow names
- User input
"""

import re


def validate_device_name(device: str):

    if len(device) < 3:
        return False

    return True


def validate_ip(ip_address: str):
    """
    Basic IPv4 validation.
    """

    pattern = r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$"

    return bool(
        re.match(pattern, ip_address)
    )


def validate_prompt_length(prompt: str):

    if len(prompt) > 5000:
        return False

    return True


def validate_workflow_name(name: str):

    allowed_workflows = [
        "restart_vpn",
        "backup_firewall",
        "security_scan",
        "drift_detection"
    ]

    return name in allowed_workflows


def validate_email(email: str):

    pattern = (
        r"[a-zA-Z0-9_.+-]+@"
        r"[a-zA-Z0-9-]+\."
        r"[a-zA-Z0-9-.]+"
    )

    return bool(
        re.match(pattern, email)
    )
