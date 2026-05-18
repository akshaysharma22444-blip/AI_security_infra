"""
netbox_client.py

Mock NetBox inventory integration.
"""

import json

NETBOX_FILE = (
    "mock_data/netbox_devices.json"
)


def get_device(device_name):

    with open(NETBOX_FILE) as file:

        devices = json.load(file)

    for device in devices:

        if (
            device["hostname"]
            == device_name
        ):

            return device

    return {
        "error": "Device not found"
    }
