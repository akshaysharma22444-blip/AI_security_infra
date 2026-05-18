"""
models.py

Enterprise database models.
"""

from sqlalchemy.orm import declarative_base

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean

Base = declarative_base()


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)

    username = Column(String)

    action = Column(String)

    severity = Column(String)

    result = Column(String)


class SecurityIncident(Base):

    __tablename__ = "security_incidents"

    id = Column(Integer, primary_key=True)

    incident_type = Column(String)

    severity = Column(String)

    blocked = Column(Boolean)


class WorkflowExecution(Base):

    __tablename__ = "workflow_executions"

    id = Column(Integer, primary_key=True)

    workflow_name = Column(String)

    status = Column(String)

    triggered_by = Column(String)
