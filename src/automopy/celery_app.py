from celery import Celery
from .config import settings

celery_app = Celery("automopy",
    broker=settings.REDIS_URL,
    backend=settings.RESULT_BACKEND,
    include=["automopy.pipeline"]  # garante que tasks sejam registradas
)

celery_app.conf.update(
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_time_limit=60*10,
    task_soft_time_limit=60*8,
    task_default_retry_delay=5,
    task_routes={
        "automopy.pipeline.*": {"queue": "default"},
    },
    beat_schedule={
        "coleta_portal_cada_15min": {
            "task": "automopy.pipeline.run_harvest",
            "schedule": 15*60,  # a cada 15 min
            "args": []
        }
    },
    timezone="America/Sao_Paulo",
)
