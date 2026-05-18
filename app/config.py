"""
config.py

Centralized platform configuration.
"""

import os

from dotenv import load_dotenv

load_dotenv()


class Settings:

    ##################################################
    # Platform Configuration
    ##################################################

    PROJECT_NAME = "SentinelAI"

    ENVIRONMENT = os.getenv(
        "ENVIRONMENT",
        "development"
    )

    ##################################################
    # Gemini / Vertex AI Configuration
    ##################################################

    GOOGLE_GENAI_USE_VERTEXAI = os.getenv(
        "GOOGLE_GENAI_USE_VERTEXAI",
        "0"
    )

    GOOGLE_CLOUD_PROJECT = os.getenv(
        "GOOGLE_CLOUD_PROJECT"
    )

    GOOGLE_CLOUD_LOCATION = os.getenv(
        "GOOGLE_CLOUD_LOCATION",
        "global"
    )

    ##################################################
    # Security
    ##################################################

    API_KEY = os.getenv(
        "API_KEY",
        "sentinel-demo-key"
    )

    ##################################################
    # Mock Enterprise Integrations
    ##################################################

    SPLUNK_URL = os.getenv(
        "SPLUNK_URL",
        "mock-splunk"
    )

    AWX_URL = os.getenv(
        "AWX_URL",
        "mock-awx"
    )

    NETBOX_URL = os.getenv(
        "NETBOX_URL",
        "mock-netbox"
    )


settings = Settings()
