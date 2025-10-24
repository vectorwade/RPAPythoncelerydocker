# já existentes
from .celery_app import celery_app
from .downloader import download_file

@celery_app.task(bind=True)
def download_file_task(self, url: str):
    return download_file(url)

# >>> NOVO: task para abrir o Metrópoles
from .fetchers.metropoles import go_home

@celery_app.task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=3)
def metropoles_home_task(self, take_screenshot: bool = True):
    path = "data/out/metropoles_home.png" if take_screenshot else None
    return go_home(headless=True, screenshot_path=path)
