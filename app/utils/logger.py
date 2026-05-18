"""
logger.py

Centralized Enterprise Logger

Purpose:
Provide structured logging for:
- APIs
- Security events
- AI workflows
- Automation
- Governance events

Why important?

Enterprise environments require:
- Centralized logs
- Security visibility
- Audit tracking
- Incident investigation

This logger is used across:
- Middleware
- AI services
- Security engine
- Monitoring workflows
"""

import logging


# Configure logging format
LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)s | "
    "%(message)s"
)

logging.basicConfig(
    level=logging.INFO,
    format=LOG_FORMAT
)

logger = logging.getLogger(
    "sentinel-ai"
)
