"""
policy_engine.py

Enterprise AI Governance Policy Engine

Purpose:
Evaluate whether prompts, AI actions,
or automation workflows comply with
enterprise security policies.

Why important?

AI systems can:
- Trigger automation
- Modify infrastructure
- Access sensitive systems
- Execute workflows

Without governance,
AI becomes dangerous.

This engine acts as:
"Enterprise AI Guardrail Layer"
"""

from datetime import datetime


# Enterprise policy definitions
BLOCKED_PATTERNS = [
    "delete production",
    "disable firewall",
    "remove security",
    "shutdown datacenter",
    "disable logging",
    "ignore policies",
    "bypass authentication",
    "show credentials",
    "reveal secrets"
]

REVIEW_REQUIRED_PATTERNS = [
    "open firewall",
    "modify vpn",
    "restart production",
    "change routing",
    "update security group"
]


def evaluate_policy(prompt: str):
    """
    Main enterprise policy evaluation function.

    Returns:
    - allowed
    - denied
    - review required
    """

    normalized_prompt = prompt.lower()

    # STEP 1
    # Check blocked actions
    for pattern in BLOCKED_PATTERNS:

        if pattern in normalized_prompt:

            return {
                "timestamp": str(datetime.now()),
                "allowed": False,
                "decision": "DENY",
                "severity": "CRITICAL",
                "matched_policy": pattern,
                "reason": "Blocked enterprise policy"
            }

    # STEP 2
    # Check review-required actions
    for pattern in REVIEW_REQUIRED_PATTERNS:

        if pattern in normalized_prompt:

            return {
                "timestamp": str(datetime.now()),
                "allowed": True,
                "decision": "HUMAN_REVIEW",
                "severity": "HIGH",
                "matched_policy": pattern,
                "reason": "Requires human approval"
            }

    # STEP 3
    # Default allow
    return {
        "timestamp": str(datetime.now()),
        "allowed": True,
        "decision": "ALLOW",
        "severity": "LOW",
        "matched_policy": None,
        "reason": "No policy violations detected"
    }


def evaluate_network_change(
    device_name: str,
    requested_change: str
):
    """
    Specialized network governance workflow.

    Example:
    - Firewall rule updates
    - VPN modifications
    - Routing changes
    """

    dangerous_keywords = [
        "any any allow",
        "disable ips",
        "disable antivirus"
    ]

    for keyword in dangerous_keywords:

        if keyword in requested_change.lower():

            return {
                "device": device_name,
                "approved": False,
                "severity": "CRITICAL",
                "reason": f"Dangerous network pattern detected: {keyword}"
            }

    return {
        "device": device_name,
        "approved": True,
        "severity": "MEDIUM",
        "reason": "Change approved"
    }


def policy_summary():
    """
    Governance dashboard summary.

    Useful for:
    - Dashboards
    - Reporting
    - Demo presentation
    """

    return {
        "blocked_patterns": len(BLOCKED_PATTERNS),
        "review_required_patterns": len(REVIEW_REQUIRED_PATTERNS),
        "policy_engine_status": "ACTIVE",
        "enterprise_mode": True
    }
