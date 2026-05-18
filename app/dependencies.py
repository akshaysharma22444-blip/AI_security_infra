"""
dependencies.py

Shared FastAPI dependencies.
"""

from fastapi import Header
from fastapi import HTTPException
from fastapi import Depends

from app.security.rbac import (
    validate_role
)


async def verify_api_key(
    x_api_key: str = Header(default=None)
):

    if x_api_key != "sentinel-demo-key":

        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    return True


async def get_current_user():

    return {
        "username": "akshay",
        "role": "admin"
    }


async def require_admin(
    user=Depends(get_current_user)
):

    allowed = validate_role(
        user["role"],
        "modify_firewall"
    )

    if not allowed:

        raise HTTPException(
            status_code=403,
            detail="Insufficient permissions"
        )

    return user
