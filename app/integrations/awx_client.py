"""
awx_client.py

Mock AWX automation integration.
"""

import time


def trigger_awx_job(
    job_name: str
):
    """
    Simulate automation workflow.
    """

    print(
        f"Executing workflow: {job_name}"
    )

    time.sleep(2)

    return {
        "job_name": job_name,
        "status": "successful",
        "tasks": [
            "Collected diagnostics",
            "Restarted service",
            "Validated connectivity"
        ]
    }
