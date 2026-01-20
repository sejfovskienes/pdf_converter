from pathlib import Path

BASE_DRIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DRIR / "uploads"
OUTPUT_DIR = BASE_DRIR / "outputs"

UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

RABBIT_URL = "amqp://guest:guest@localhost:5672//"