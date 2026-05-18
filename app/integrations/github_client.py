"""
github_client.py

Mock GitHub integration.
"""


def push_config_backup(
    device_name: str
):
    """
    Simulate GitHub backup push.
    """

    return {
        "status": "success",
        "repository": "sentinel-config-backups",
        "device": device_name
    }
