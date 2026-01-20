from celery import Celery
from app.core.config import RABBIT_URL

celery = Celery(
    "pdf_worker",
    broker="amqp://myuser:mypassword@localhost:5672//",  
    backend="redis://localhost:6379/0"                   
)

celery.conf.task_routes = {
    "app.workers.tasks.convert_task": {"queue": "pdf"},
}