"""
security_schema.py

Pydantic security schemas used across
the SentinelAI platform.

Purpose:
Validate and standardize:
- Security events
- AI governance decisions
- Risk scoring responses
- Compliance alerts
- Incident reports

Why important?

Enterprise platforms require:
- Strict validation
- Consistent API responses
- Structured security events
- Audit-friendly data models

FastAPI uses these schemas for:
- Request validation
- Response validation
- Swagger documentation
- API consistency
"""

from pydantic import BaseModel
from pydantic import Field

from typing import Optional
from typing import List

from datetime import datetime


class SecurityEvent(BaseModel):
    """
    Generic enterprise security event.

    Example:
    - Prompt injection detected
    - Unauthorized access attempt
    - Firewall policy violation
    """

    timestamp: str = Field(
        default=str(datetime.now())
    )

    severity: str = Field(
        example="HIGH"
    )

    event_type: str = Field(
        example="PROMPT_INJECTION"
    )

    user: str = Field(
        example="akshay"
    )

    source_ip: Optional[str] = Field(
        default="127.0.0.1"
    )

    description: str = Field(
        example="Malicious prompt blocked"
    )

    blocked: bool = Field(
        default=False
    )


class RiskAnalysisResponse(BaseModel):
    """
    AI governance risk analysis model.

    Used by:
    - Policy engine
    - Security routes
    - Dashboard APIs
    """

    risk_level: str = Field(
        example="CRITICAL"
    )

    risk_score: int = Field(
        example=95
    )

    recommendation: str = Field(
        example="Human approval required"
    )

    allowed: bool = Field(
        default=False
    )


class ComplianceValidationResponse(BaseModel):
    """
    Compliance validation response.

    Used for:
    - SOC2
    - HIPAA
    - PCI-DSS
    governance workflows.
    """

    framework: str = Field(
        example="SOC2"
    )

    compliant: bool = Field(
        default=True
    )

    violations: List[str] = Field(
        default=[]
    )

    requires_approval: bool = Field(
        default=False
    )


class PromptInspectionResponse(BaseModel):
    """
    Prompt inspection results.

    Simulates Lobster Trap style
    AI security inspection.
    """

    prompt_safe: bool = Field(
        default=True
    )

    injection_detected: bool = Field(
        default=False
    )

    pii_detected: bool = Field(
        default=False
    )

    suspicious_keywords: List[str] = Field(
        default=[]
    )

    decision: str = Field(
        example="ALLOW"
    )


class AuditLogEntry(BaseModel):
    """
    Enterprise audit log model.

    Important for:
    - Governance
    - Compliance
    - Security visibility
    """

    timestamp: str = Field(
        default=str(datetime.now())
    )

    username: str = Field(
        example="admin"
    )

    action: str = Field(
        example="modify_firewall"
    )

    target_resource: str = Field(
        example="FW-DC1"
    )

    result: str = Field(
        example="SUCCESS"
    )

    risk_level: str = Field(
        example="HIGH"
    )


class IncidentResponse(BaseModel):
    """
    Enterprise incident workflow model.

    Used for:
    - Security incidents
    - VPN failures
    - Infrastructure outages
    """

    incident_id: str = Field(
        example="INC-1001"
    )

    severity: str = Field(
        example="CRITICAL"
    )

    affected_device: str = Field(
        example="FW-DC1"
    )

    root_cause: str = Field(
        example="VPN tunnel instability"
    )

    remediation_action: str = Field(
        example="Restart IPSec service"
    )

    automation_triggered: bool = Field(
        default=True
    )


class GovernanceDecision(BaseModel):
    """
    Enterprise AI governance decision model.

    Used by:
    - Policy engine
    - RBAC
    - AI workflows
    """

    decision: str = Field(
        example="ALLOW"
    )

    approved_by: Optional[str] = Field(
        default=None
    )

    requires_human_review: bool = Field(
        default=False
    )

    governance_reason: str = Field(
        example="No policy violations detected"
    )


class DeviceSecurityStatus(BaseModel):
    """
    Infrastructure security posture model.

    Used for:
    - Dashboards
    - Monitoring
    - Compliance visibility
    """

    hostname: str = Field(
        example="FW-DC1"
    )

    device_type: str = Field(
        example="Firewall"
    )

    compliance_status: str = Field(
        example="HEALTHY"
    )

    vulnerabilities_detected: int = Field(
        default=0
    )

    last_scan_time: str = Field(
        default=str(datetime.now())
    )


class ThreatDetectionResponse(BaseModel):
    """
    Threat detection response schema.

    Used by:
    - Security agent
    - Threat analysis workflows
    """

    threat_detected: bool = Field(
        default=False
    )

    threat_type: Optional[str] = Field(
        default=None
    )

    severity: str = Field(
        example="MEDIUM"
    )

    mitigation: str = Field(
        example="Monitor activity"
    )
