"""
test_agents.py

Tests for enterprise AI agents.

Purpose:
Validate:
- Network agent
- Security agent
- Compliance agent
- Remediation agent

Enterprise systems rely heavily on:
- Agent reliability
- Predictable automation
- Governance workflows
"""

from app.agents.network_agent import NetworkAgent

from app.agents.security_agent import SecurityAgent

from app.agents.compliance_agent import ComplianceAgent

from app.agents.remediation_agent import RemediationAgent


network_agent = NetworkAgent()

security_agent = SecurityAgent()

compliance_agent = ComplianceAgent()

remediation_agent = RemediationAgent()


def test_network_agent():

    result = network_agent.analyze_network_issue(
        "VPN outage"
    )

    assert "recommendation" in result


def test_security_agent():

    result = security_agent.inspect_activity(
        "credential exposure"
    )

    assert result is not None


def test_compliance_agent():

    result = compliance_agent.validate_change(
        user="akshay",
        target_device="FW-DC1",
        requested_action="Open firewall access"
    )

    assert "status" in result


def test_remediation_agent():

    result = remediation_agent.recommend_fix(
        "VPN tunnel down"
    )

    assert "recommended_action" in result
