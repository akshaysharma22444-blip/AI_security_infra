"""
workflow_service.py

Enterprise workflow orchestration.
"""

from app.agents.network_agent import (
    NetworkAgent
)

from app.agents.security_agent import (
    SecurityAgent
)

from app.agents.remediation_agent import (
    RemediationAgent
)

network_agent = NetworkAgent()

security_agent = SecurityAgent()

remediation_agent = RemediationAgent()


async def execute_incident_workflow(
    issue: str
):
    """
    Multi-agent orchestration workflow.
    """

    network_result = (
        network_agent.analyze_network_issue(
            issue
        )
    )

    security_result = (
        security_agent.inspect_activity(
            issue
        )
    )

    remediation_result = (
        remediation_agent.recommend_fix(
            issue
        )
    )

    return {
        "workflow_status": "completed",
        "network_analysis": network_result,
        "security_analysis": security_result,
        "remediation": remediation_result
    }
