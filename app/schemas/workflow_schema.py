"""
workflow_schema.py

Workflow schemas used across
SentinelAI enterprise orchestration.

Purpose:
Validate:
- Automation workflows
- Incident workflows
- Remediation actions
- Governance approvals
"""

from pydantic import BaseModel
from pydantic import Field

from typing import Optional
from typing import List

from datetime import datetime


class WorkflowRequest(BaseModel):

    workflow_name: str = Field(
        example="restart_vpn"
    )

    target_device: str = Field(
        example="FW-DC1"
    )

    requested_by: str = Field(
        example="akshay"
    )

    reason: str = Field(
        example="VPN instability detected"
    )


class WorkflowResponse(BaseModel):

    workflow_id: str = Field(
        example="WF-1001"
    )

    workflow_name: str

    execution_status: str = Field(
        example="SUCCESS"
    )

    target_device: str

    started_at: str = Field(
        default=str(datetime.now())
    )

    completed_at: Optional[str] = None

    tasks_executed: List[str] = Field(
        default=[]
    )


class RemediationWorkflow(BaseModel):

    incident_id: str = Field(
        example="INC-1001"
    )

    detected_issue: str = Field(
        example="VPN tunnel down"
    )

    remediation_action: str = Field(
        example="Restart IPSec service"
    )

    automation_triggered: bool = True

    approval_required: bool = False


class ApprovalWorkflow(BaseModel):

    request_id: str = Field(
        example="APR-1001"
    )

    requested_action: str = Field(
        example="Modify firewall policy"
    )

    approver: Optional[str] = None

    approval_status: str = Field(
        example="PENDING"
    )

    governance_reason: str = Field(
        example="Firewall changes require approval"
    )
