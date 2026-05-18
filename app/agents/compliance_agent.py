"""
compliance_agent.py

Enterprise Compliance AI Agent

Purpose:
This AI agent validates whether requested
changes comply with enterprise security
and governance policies.

Why important?
Large enterprises must comply with:
- SOC2
- HIPAA
- PCI-DSS
- ISO27001
- Internal governance standards

This agent simulates an enterprise
compliance validation engine.

Example:
User requests:
"Open firewall access to internet"

Compliance agent checks:
- Is destination approved?
- Is port risky?
- Does change violate policy?
- Is approval required?
"""

from datetime import datetime


class ComplianceAgent:
    """
    Enterprise compliance validation agent.
    """

    def __init__(self):

        self.frameworks = [
            "SOC2",
            "HIPAA",
            "PCI-DSS",
            "ISO27001"
        ]

    def validate_change(
        self,
        user,
        target_device,
        requested_action
    ):
        """
        Main compliance validation workflow.

        Parameters:
        - user
        - target device
        - requested action

        Returns:
        - compliance decision
        """

        action = requested_action.lower()

        # Example risky patterns
        restricted_actions = [
            "delete firewall",
            "disable logging",
            "remove encryption",
            "disable mfa"
        ]

        for item in restricted_actions:

            if item in action:

                return {
                    "timestamp": str(datetime.now()),
                    "status": "NON_COMPLIANT",
                    "framework": "SOC2",
                    "reason": f"Restricted action detected: {item}",
                    "requires_human_approval": True
                }

        # Example medium risk actions
        if "open firewall" in action:

            return {
                "timestamp": str(datetime.now()),
                "status": "REVIEW_REQUIRED",
                "framework": "PCI-DSS",
                "reason": "Firewall modification requires approval",
                "requires_human_approval": True
            }

        # Default compliant response
        return {
            "timestamp": str(datetime.now()),
            "status": "COMPLIANT",
            "framework": "SOC2",
            "reason": "No compliance violations detected",
            "requires_human_approval": False
        }

    def validate_data_access(
        self,
        data_type
    ):
        """
        Validate whether AI agents
        are allowed to access data.

        Example:
        - Customer PII
        - Financial records
        - Security logs
        """

        sensitive_data = [
            "pii",
            "financial",
            "credentials",
            "medical"
        ]

        if data_type.lower() in sensitive_data:

            return {
                "allowed": False,
                "reason": "Sensitive data requires elevated approval"
            }

        return {
            "allowed": True
        }

    def audit_compliance_summary(self):
        """
        Simulated enterprise compliance summary.

        Useful for:
        - Dashboards
        - Executive reporting
        - Governance metrics
        """

        return {
            "frameworks_enabled": self.frameworks,
            "audit_status": "HEALTHY",
            "violations_detected": 2,
            "approved_changes": 18,
            "blocked_changes": 3
        }
