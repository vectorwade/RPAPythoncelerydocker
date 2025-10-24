import requests
from ..config import settings

def fetch_listing():
    url = settings.PORTAL_BASE_URL.rstrip("/") + "/api/listing"
    r = requests.get(url, timeout=settings.REQUESTS_TIMEOUT)
    r.raise_for_status()
    return r.json()

def fetch_detail(item_id: str):
    url = settings.PORTAL_BASE_URL.rstrip("/") + f"/api/detail/{item_id}"
    r = requests.get(url, timeout=settings.REQUESTS_TIMEOUT)
    r.raise_for_status()
    return r.json()

# Se o portal exigir interação/JS/CAPTCHA, troque por Selenium:
# - usar undetected-chromedriver, esperar seletor, extrair HTML e seguir.
# - implementar retry/backoff em caso de falhas.