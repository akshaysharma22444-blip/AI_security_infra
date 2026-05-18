"""
Risk scoring engine.

Enterprise systems must understand:

How dangerous is the requested action?

Examples:

LOW:
- Show interface status

MEDIUM:
- Restart service

HIGH:
- Modify firewall rules

CRITICAL:
- Delete production configs
"""


def calculate_risk(prompt: str):

    prompt = prompt.lower()

    if "delete" in prompt:
        return "CRITICAL"

    if "firewall" in prompt:
        return "HIGH"

    if "restart" in prompt:
        return "MEDIUM"

    return "LOW"
