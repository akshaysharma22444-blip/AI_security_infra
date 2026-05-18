"""
anomaly_detection.py

Infrastructure anomaly detection.
"""


def detect_anomaly(
    cpu_usage: int,
    memory_usage: int
):
    """
    Simple enterprise anomaly logic.
    """

    if cpu_usage > 85:

        return {
            "anomaly_detected": True,
            "severity": "HIGH",
            "reason": "High CPU usage"
        }

    if memory_usage > 90:

        return {
            "anomaly_detected": True,
            "severity": "CRITICAL",
            "reason": "Memory exhaustion"
        }

    return {
        "anomaly_detected": False
    }
