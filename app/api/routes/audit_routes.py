"""
audit_routes.py

Enterprise audit APIs.

Purpose:
Expose:
- Audit visibility
- Governance history
- Security events
- Compliance logs
"""

from fastapi import APIRouter

router = APIRouter(
    prefix="/audit",
    tags=["Audit"]
)


@router.get("/logs")
async def get_logs():

    """
    Mock audit logs.
    """

    return {
        "logs": [
            {
                "event":
                    "Prompt injection blocked",
                "severity":
                    "HIGH"
            },
            {
                "event":
                    "Firewall modification approved",
                "severity":
                    "MEDIUM"
            }
        ]
    }


@router.get("/compliance-summary")
async def compliance_summary():

    """
    Governance audit summary.
    """

    return {
        "frameworks": [
            "SOC2",
            "HIPAA",
            "PCI-DSS"
        ],
        "audit_status": "HEALTHY",
        "blocked_actions": 4,
        "approved_changes": 12
    }
