"""
ai_routes.py

Main AI API Routes

Purpose:
Expose enterprise AI workflows through FastAPI APIs.

These APIs simulate:
- AI governance
- Enterprise automation
- Security analysis
- Incident workflows
- Multi-agent orchestration

Why important?

This becomes the main entry point
for:
- Frontend dashboard
- AI assistants
- Automation systems
- Enterprise integrations
"""

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from app.schemas.prompt_schema import PromptRequest

from app.dependencies import (
    verify_api_key,
    require_admin,
    get_current_user
)

from app.services.ai_service import process_ai_request

from app.services.workflow_service import (
    execute_incident_workflow
)

from app.agents.compliance_agent import (
    ComplianceAgent
)

from app.agents.network_agent import (
    NetworkAgent
)

from app.agents.security_agent import (
    SecurityAgent
)

from app.agents.remediation_agent import (
    RemediationAgent
)

from app.integrations.awx_client import (
    trigger_awx_job
)

from app.integrations.netbox_client import (
    get_device
)

from app.integrations.zabbix_client import (
    get_device_status
)

from app.security.policy_engine import (
    evaluate_policy
)

from app.security.rbac import (
    authorize_request
)

router = APIRouter(
    prefix="/ai",
    tags=["AI Governance"]
)

# Initialize enterprise agents
compliance_agent = ComplianceAgent()

network_agent = NetworkAgent()

security_agent = SecurityAgent()

remediation_agent = RemediationAgent()


@router.get("/")
async def ai_platform_status():

    """
    AI platform health endpoint.

    Useful for:
    - Kubernetes probes
    - Monitoring systems
    - Swagger testing
    """

    return {
        "platform": "SentinelAI",
        "ai_engine": "ACTIVE",
        "governance": "ENABLED",
        "multi_agent_mode": True
    }


@router.post(
    "/analyze",
    dependencies=[Depends(verify_api_key)]
)
async def analyze_prompt(
    request: PromptRequest,
    current_user=Depends(get_current_user)
):

    """
    Main enterprise AI workflow.

    FLOW:
    User Request
        ↓
    Authentication
        ↓
    RBAC
        ↓
    Policy Engine
        ↓
    AI Security Inspection
        ↓
    Gemini Analysis
        ↓
    Audit Logging
        ↓
    Response
    """

    # RBAC authorization
    authorization = authorize_request(
        username=current_user["username"],
        role=current_user["role"],
        action="analyze_prompt",
        target_resource=request.target_device
    )

    if not authorization["authorized"]:

        raise HTTPException(
            status_code=403,
            detail=authorization
        )

    # Enterprise policy evaluation
    policy_result = evaluate_policy(
        request.prompt
    )

    if policy_result["decision"] == "DENY":

        raise HTTPException(
            status_code=403,
            detail=policy_result
        )

    # Main AI orchestration
    result = await process_ai_request(
        request
    )

    return {
        "user": current_user,
        "policy_result": policy_result,
        "ai_result": result
    }


@router.get(
    "/incident/{issue}",
    dependencies=[Depends(verify_api_key)]
)
async def incident_workflow(
    issue: str
):

    """
    Simulated enterprise incident workflow.

    Example:
    /ai/incident/vpn-down

    Multi-agent orchestration:
    - Network Agent
    - Security Agent
    - Remediation Agent
    """

    workflow = await execute_incident_workflow(
        issue
    )

    return workflow


@router.get(
    "/device-analysis/{device}",
    dependencies=[Depends(verify_api_key)]
)
async def analyze_device(
    device: str
):

    """
    Enterprise device investigation workflow.

    Simulates:
    - NetBox inventory lookup
    - Zabbix monitoring
    - AI analysis
    """

    inventory = get_device(device)

    monitoring = get_device_status(device)

    network_analysis = (
        network_agent.analyze_network_issue(
            f"{device} health analysis"
        )
    )

    return {
        "inventory": inventory,
        "monitoring": monitoring,
        "network_analysis": network_analysis
    }


@router.post(
    "/remediate/{device}",
    dependencies=[Depends(require_admin)]
)
async def remediate_issue(
    device: str
):

    """
    Enterprise remediation workflow.

    Simulates:
    - AI remediation recommendation
    - Automation execution
    - AWX orchestration
    """

    remediation = (
        remediation_agent.recommend_fix(
            f"VPN issue on {device}"
        )
    )

    automation = trigger_awx_job(
        "restart_vpn"
    )

    return {
        "device": device,
        "remediation": remediation,
        "automation": automation
    }


@router.post(
    "/compliance-check",
    dependencies=[Depends(verify_api_key)]
)
async def compliance_validation(
    request: PromptRequest
):

    """
    Enterprise compliance validation.

    Demonstrates:
    - SOC2
    - HIPAA
    - PCI-DSS
    governance workflows.
    """

    compliance_result = (
        compliance_agent.validate_change(
            user=request.user,
            target_device=request.target_device,
            requested_action=request.prompt
        )
    )

    return compliance_result


@router.get(
    "/security-review/{activity}",
    dependencies=[Depends(verify_api_key)]
)
async def security_review(
    activity: str
):

    """
    Enterprise AI security analysis.

    Simulates:
    - Threat analysis
    - Prompt inspection
    - Security governance
    """

    security_result = (
        security_agent.inspect_activity(
            activity
        )
    )

    return {
        "activity": activity,
        "security_analysis": security_result
    }


@router.get(
    "/dashboard-summary",
    dependencies=[Depends(verify_api_key)]
)
async def dashboard_summary():

    """
    Executive dashboard summary.

    Useful for hackathon demos.
    """

    return {
        "platform": "SentinelAI",
        "active_agents": 4,
        "blocked_prompts": 12,
        "approved_workflows": 26,
        "security_incidents": 3,
        "automation_jobs": 18,
        "compliance_status": "HEALTHY",
        "enterprise_mode": True
    }
