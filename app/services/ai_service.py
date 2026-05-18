"""
AI Service Layer
Handles AI processing logic.
"""

from app.integrations.gemini_client import GeminiClient


class AIService:
    """
    AI Service wrapper for Gemini interactions.
    """

    def __init__(self):
        self.client = GeminiClient()

    async def ask_ai(self, prompt: str):
        """
        Process AI prompt.
        """

        response = self.client.generate_response(prompt)

        return {
            "status": "success",
            "data": response
        }


# Global instance
ai_service = AIService()


async def process_ai_request(prompt: str):
    """
    Used by ai_routes.py
    """

    return await ai_service.ask_ai(prompt)
