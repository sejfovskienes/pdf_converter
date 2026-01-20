from fastapi import APIRouter, UploadFile, File
from celery.result import AsyncResult
from app.services.storage import save_upload
from app.workers.tasks import convert_task
from app.workers.celery_app import celery as celery_app

router = APIRouter()

@router.post("/jobs")
async def create_job(file: UploadFile = File(...)):
    input_path = await save_upload(file)
    task = convert_task.delay(str(input_path))
    return {"job_id": task.id}

@router.get("/jobs/{task_id}")
def job_status(task_id: str):
    result = AsyncResult(task_id, app=celery_app)
    return {
        "status": result.state,        # PENDING / SUCCESS / FAILURE
        "result": result.result if result.ready() else None
    }