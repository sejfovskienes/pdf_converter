from pathlib import Path
from uuid import uuid4
import shutil
from fastapi import UploadFile
from app.core.config import UPLOAD_DIR, OUTPUT_DIR

async def save_upload(upload_file: UploadFile) -> Path:
    file_name = f"{uuid4()}_{upload_file.filename}"
    path = UPLOAD_DIR / file_name

    with open(path, "wb") as f:
        shutil.copyfileobj(upload_file.file, f)

        return path
    
def output_path(input_path: Path) -> Path:
    return OUTPUT_DIR / f"{input_path.stem}.pdf"    