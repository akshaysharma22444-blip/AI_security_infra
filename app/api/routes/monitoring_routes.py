from fastapi import APIRouter

from app.integrations.zabbix_client import get_device_status

router = APIRouter(prefix="/monitoring", tags=["Monitoring"])


@router.get("/device/{device}")
async def device_health(device: str):

    return get_device_status(device)
