"""
Pydantic schema validation.

Why important?

Enterprise systems must validate:
- User inputs
- AI prompts
- Device names
- Commands
- Workflow requests

This prevents:
- Invalid requests
- Malformed payloads
- Certain injection attempts
"""

from pydantic import BaseModel


class PromptRequest(BaseModel):
    user: str
    prompt: str
    target_device: str
