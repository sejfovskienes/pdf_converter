from pathlib import Path 
from app.workers.celery_app import celery
from app.services.converter import convert_to_pdf
from app.services.storage import output_path

@celery.task(bind=True)
def convert_task(self, input_path_str: str) -> str:
    input_path = Path(input_path_str)
    output = output_path(input_path)

    convert_to_pdf(input_path, output)

    return str(output)