import subprocess
from pathlib import Path

def convert_to_pdf(input_path: Path, output_path: Path) -> None:
    command = [
        "libreoffice",
        "--headless",
        "--convert-to",
        "pdf",
        "--outdir",
        str(output_path.parent),
        str(input_path),
    ]
    subprocess.run(command, check=True)