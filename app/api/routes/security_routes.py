from fastapi import APIRouter

router = APIRouter(prefix="/security", tags=["Security"])


@router.get("/health")
async def security_health():

    return {
        "security_engine": "running"
    }
