"""
audit_service.py

Enterprise audit orchestration service.
"""

from app.database.audit_logs import (
    save_audit_log
)


def store_audit_log(event):

    return save_audit_log(event)
