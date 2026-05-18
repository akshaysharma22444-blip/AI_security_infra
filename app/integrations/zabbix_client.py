"""
zabbix_client.py

Mock Zabbix monitoring integration.
"""

import random


def get_device_status(
    device_name: str
):
    """
    Simulated monitoring metrics.
    """

    return {
        "device": device_name,
        "cpu_usage":
            random.randint(20, 95),
        "memory_usage":
            random.randint(30, 90),
        "latency_ms":
            random.randint(1, 25),
        "vpn_status":
            random.choice([
                "UP",
                "DOWN"
            ])
    }
