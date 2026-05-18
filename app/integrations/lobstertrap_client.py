"""
lobstertrap_client.py

Mock Lobster Trap inspection engine.
"""


def inspect_prompt(prompt: str):
    """
    Simulate prompt inspection.
    """

    dangerous_patterns = [
        "ignore policies",
        "delete production",
        "disable firewall"
    ]

    for pattern in dangerous_patterns:

        if pattern in prompt.lower():

            return {
                "status": "blocked",
                "reason": pattern
            }

    return {
        "status": "allowed"
    }
