"""
splunk_client.py

Mock Splunk SIEM integration.
"""

import json

from datetime import datetime

LOG_FILE = "mock_data/splunk_logs.json"


def send_to_splunk(event):

    log_entry = {
        "timestamp": str(datetime.now()),
        "event": event
    }

    try:

        with open(LOG_FILE, "r") as file:

            logs = json.load(file)

    except:

        logs = []

    logs.append(log_entry)

    with open(LOG_FILE, "w") as file:

        json.dump(
            logs,
            file,
            indent=4
        )

    return {
        "status": "logged"
    }
