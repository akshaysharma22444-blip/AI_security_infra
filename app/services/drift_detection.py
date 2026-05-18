"""
drift_detection.py

Enterprise configuration drift detection.
"""


def detect_config_drift(
    running_config: str,
    baseline_config: str
):
    """
    Compare configs for drift.
    """

    if running_config != baseline_config:

        return {
            "drift_detected": True,
            "severity": "MEDIUM"
        }

    return {
        "drift_detected": False
    }
