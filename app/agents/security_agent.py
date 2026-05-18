"""
Security Agent.

Responsibilities:
- Threat analysis
- Prompt attack detection
- Compliance validation
- Security drift monitoring
- AI governance checks
"""


class SecurityAgent:

    def inspect_activity(self, activity):

        if "credential" in activity:
            return "Potential credential exposure"

        return "No major threat detected"
