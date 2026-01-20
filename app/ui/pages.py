from nicegui import ui
import requests
import asyncio

API_URL = "http://localhost:8000/api"

@ui.page('/')
def index():
    ui.label("PDF Converter").classes("text-2xl font-bold mb-4")

    status = ui.label("")
    download = ui.link("", "").classes("hidden text-blue-600 underline")

    async def handle_upload(e):
        # Get filename - it might be in different attributes depending on version
        filename = getattr(e, 'name', None) or getattr(e, 'filename', 'uploaded_file')
        
        status.text = f"Uploading {filename}..."

        try:
            # Read the file content
            file_content = e.content.read()
            
            response = requests.post(
                f"{API_URL}/jobs",
                files={"file": (filename, file_content)},
            )
            response.raise_for_status()
        except Exception as e_err:
            status.text = f"Upload failed: {e_err}"
            return

        job_id = response.json()["job_id"]
        status.text = "Conversion started..."

        while True:
            await asyncio.sleep(1)
            try:
                res = requests.get(f"{API_URL}/jobs/{job_id}").json()
            except Exception as e_err:
                status.text = f"Polling error: {e_err}"
                return

            if res["status"] == "SUCCESS":
                output_file = res["result"]
                download.text = "Download PDF"
                download.href = f"/outputs/{output_file}"
                download.classes(remove="hidden")
                status.text = "Conversion complete!"
                return

            if res["status"] == "FAILURE":
                status.text = "Conversion failed"
                return

    ui.upload(
        label="Upload document",
        auto_upload=True,
        on_upload=handle_upload,
    )