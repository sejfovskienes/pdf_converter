from fastapi import FastAPI
from nicegui import ui
from app.api.jobs import router as jobs_router


app = FastAPI()
app.include_router(jobs_router, prefix="/api")

# from app.ui import pages
# ui.run_with(app)
