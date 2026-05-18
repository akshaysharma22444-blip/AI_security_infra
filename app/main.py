"""
main.py

SentinelAI FastAPI Application Entry Point.
"""

from fastapi import FastAPI

from app.middleware.auth_middleware import (
    AuthMiddleware
)

from app.middleware.logging_middleware import (
    LoggingMiddleware
)

from app.api.routes.ai_routes import (
    router as ai_router
)

from app.api.routes.auth_routes import (
    router as auth_router
)

from app.api.routes.security_routes import (
    router as security_router
)

from app.api.routes.awx_routes import (
    router as awx_router
)

from app.api.routes.monitoring_routes import (
    router as monitoring_router
)

from app.api.routes.audit_routes import (
    router as audit_router
)

app = FastAPI(
    title="SentinelAI",
    version="1.0.0"
)

# Middleware
app.add_middleware(
    AuthMiddleware
)

app.add_middleware(
    LoggingMiddleware
)

# Routes
app.include_router(auth_router)

app.include_router(ai_router)

app.include_router(security_router)

app.include_router(awx_router)

app.include_router(monitoring_router)

app.include_router(audit_router)


@app.get("/")
async def root():

    return {
        "platform": "SentinelAI",
        "status": "running",
        "enterprise_mode": True
    }
