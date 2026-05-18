"""
auth_routes.py

Enterprise authentication APIs.

Purpose:
Simulate:
- Login
- Token validation
- Identity workflows
- Session validation

Hackathon Note:
This uses simplified authentication.
"""

from fastapi import APIRouter
from fastapi import HTTPException

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
async def login(
    username: str,
    password: str
):
    """
    Mock login endpoint.
    """

    if (
        username == "admin"
        and password == "admin123"
    ):

        return {
            "status": "success",
            "token": "sentinel-demo-token",
            "role": "admin"
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid credentials"
    )


@router.get("/validate-token")
async def validate_token():

    """
    Simulated token validation.
    """

    return {
        "status": "valid",
        "user": "akshay",
        "role": "admin"
    }


@router.get("/me")
async def current_user():

    """
    Simulated current user profile.
    """

    return {
        "username": "akshay",
        "role": "admin",
        "permissions": [
            "modify_firewall",
            "execute_automation",
            "view_logs"
        ]
    }
