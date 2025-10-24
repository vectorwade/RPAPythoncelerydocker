from celery import shared_task, chain
from .fetchers.portal_x import fetch_listing, fetch_detail
from .parsers.portal_x import parse_listing, parse_detail
from . import storage

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, retry_backoff_max=300, max_retries=5)
def task_fetch_listing(self):
    raw = fetch_listing()
    return parse_listing(raw)

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=5)
def task_fetch_detail(self, item_id: str):
    raw = fetch_detail(item_id)
    return parse_detail(raw)

@shared_task
def task_store(items: list[dict]):
    storage.upsert_items(items)
    return {"stored": len(items)}

@shared_task
def run_harvest():
    listing = task_fetch_listing.s() # pyright: ignore[reportCallIssue]
    def _build(details: list[dict]):
        return task_store.s(details)

    # encadeia: lista -> n detalhes em paralelo -> store
    # aqui fazemos fan-out manual:
    res = listing.apply()
    ids = [x["id"] for x in res.result]
    detail_results = [task_fetch_detail.s(i) for i in ids] # pyright: ignore[reportCallIssue]
    group_res = [r.apply() for r in detail_results]
    parsed = [r.result for r in group_res]
    return task_store.apply_async(args=[parsed]).get()
