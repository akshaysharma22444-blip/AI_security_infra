"""
Gemini Client Integration
Handles communication with Google Gemini models.
"""

import os


class GeminiClient:
    """
    Gemini AI Client
    """

    def __init__(self):
        self.project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
        self.location = os.getenv("GOOGLE_CLOUD_LOCATION")

    def generate_response(self, prompt: str):
        """
        Mock Gemini response for hackathon demo.
        Replace with actual Gemini API later.
        """

        return {
            "model": "gemini-2.0-flash",
            "prompt": prompt,
            "response": f"AI processed response for: {prompt}",
            "status": "success"
        }
