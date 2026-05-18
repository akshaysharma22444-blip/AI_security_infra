from fastapi import APIRouter

from app.integrations.awx_client import trigger_awx_job

router = APIRouter(prefix="/awx", tags=["AWX"])


@router.post("/run-job/{job_id}")
async def run_job(job_id: int):

    return trigger_awx_job(job_id)
