"""
rbac.py

Role Based Access Control (RBAC)

Purpose:
Control what users are allowed to do.

Why important?

Enterprise AI systems MUST prevent:
- Unauthorized firewall modifications
- Dangerous automation execution
- Production changes by junior users
- Sensitive AI operations by unapproved users

This file simulates enterprise-grade
authorization logic.

Example Roles:
- viewer
- operator
- security_analyst
- admin

Example Actions:
- read_logs
- restart_service
- modify_firewall
- delete_config
"""

from datetime import datetime


# Role definitions
ROLE_PERMISSIONS = {

    "viewer": [
        "read_logs",
        "view_dashboard",
        "view_inventory"
    ],

    "operator": [
        "read_logs",
        "restart_service",
        "run_diagnostics",
        "view_inventory"
    ],

    "security_analyst": [
        "read_logs",
        "run_security_scan",
        "view_inventory",
        "analyze_prompt",
        "review_incidents"
    ],

    "admin": [
        "read_logs",
        "restart_service",
        "modify_firewall",
        "delete_config",
        "run_security_scan",
        "approve_changes",
        "execute_automation",
        "view_inventory"
    ]
}


def validate_role(
    user_role: str,
    requested_action: str
):
    """
    Validate whether user role
    can perform requested action.

    Returns:
    - True
    - False
    """

    allowed_actions = ROLE_PERMISSIONS.get(
        user_role,
        []
    )

    return requested_action in allowed_actions


def get_role_permissions(role: str):
    """
    Return permissions assigned to role.
    """

    return ROLE_PERMISSIONS.get(role, [])


def authorize_request(
    username: str,
    role: str,
    action: str,
    target_resource: str
):
    """
    Enterprise authorization workflow.

    This simulates:
    - IAM authorization
    - Governance controls
    - Approval validation

    Example:
    User tries to:
    - Modify firewall
    - Delete configuration
    - Execute automation
    """

    authorized = validate_role(
        role,
        action
    )

    if not authorized:

        return {
            "timestamp": str(datetime.now()),
            "username": username,
            "role": role,
            "authorized": False,
            "action": action,
            "resource": target_resource,
            "reason": "Insufficient permissions"
        }

    return {
        "timestamp": str(datetime.now()),
        "username": username,
        "role": role,
        "authorized": True,
        "action": action,
        "resource": target_resource,
        "reason": "Access granted"
    }


def list_all_roles():
    """
    Returns all supported enterprise roles.
    """

    return list(ROLE_PERMISSIONS.keys())
