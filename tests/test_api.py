"""
test_api.py

API tests for SentinelAI platform.

Purpose:
Validate:
- API availability
- AI routes
- Monitoring routes
- Security workflows
- Governance APIs

Why important?

Enterprise systems require:
- Reliability
- Validation
- CI/CD testing
- Regression protection
"""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_endpoint():

    response = client.get(
        "/",
        headers={
            "x-api-key": "sentinel-demo-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["platform"] == "SentinelAI"


def test_ai_platform_status():

    response = client.get(
        "/ai/",
        headers={
            "x-api-key": "sentinel-demo-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["ai_engine"] == "ACTIVE"


def test_dashboard_summary():

    response = client.get(
        "/ai/dashboard-summary",
        headers={
            "x-api-key": "sentinel-demo-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "blocked_prompts" in data


def test_device_analysis():

    response = client.get(
        "/ai/device-analysis/FW-DC1",
        headers={
            "x-api-key": "sentinel-demo-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "inventory" in data


def test_monitoring_health():

    response = client.get(
        "/monitoring/device-health/FW-DC1",
        headers={
            "x-api-key": "sentinel-demo-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "cpu_usage" in data


def test_inventory_lookup():

    response = client.get(
        "/monitoring/inventory/FW-DC1",
        headers={
            "x-api-key": "sentinel-demo-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["hostname"] == "FW-DC1"


def test_security_risk_api():

    response = client.get(
        "/security/risk/delete-firewall",
        headers={
            "x-api-key": "sentinel-demo-key"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "risk" in data


def test_unauthorized_access():

    response = client.get("/ai/")

    assert response.status_code == 401
