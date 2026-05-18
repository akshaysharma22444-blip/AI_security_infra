"""
auth_middleware.py

Enterprise Authentication Middleware

Purpose:
Intercept every incoming request and validate:
- API keys
- Authentication headers
- Access permissions

Why important?

Enterprise AI systems must NEVER expose:
- AI workflows
- Infrastructure automation
- Governance APIs
without authentication.

This middleware acts as:
"First security checkpoint"
"""

from starlette.middleware.base import BaseHTTPMiddleware

from fastapi.responses import JSONResponse

from app.utils.logger import logger


class AuthMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request,
        call_next
    ):

        # Skip auth for Swagger docs
        public_paths = [
            "/docs",
            "/openapi.json",
            "/redoc"
        ]

        if request.url.path in public_paths:

            return await call_next(request)

        # Read API key header
        api_key = request.headers.get(
            "x-api-key"
        )

        # Validate API key
        if api_key != "sentinel-demo-key":

            logger.warning(
                f"Unauthorized access attempt: "
                f"{request.client.host}"
            )

            return JSONResponse(
                status_code=401,
                content={
                    "status": "failed",
                    "reason": "Unauthorized"
                }
            )

        # Continue request
        response = await call_next(request)

        return response
