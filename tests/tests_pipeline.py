import pytest
from automopy.pipeline import task_fetch_listing, task_fetch_detail, task_store

def test_fetch_listing(monkeypatch):
    monkeypatch.setattr("automopy.pipeline.fetch_listing", lambda: [{"id":1,"title":"x","price":10}])
    items = task_fetch_listing.apply().result # pyright: ignore[reportCallIssue]
    assert items[0]["id"] == "1"

def test_detail(monkeypatch):
    monkeypatch.setattr("automopy.pipeline.fetch_detail", lambda _:"RAW")
    monkeypatch.setattr("automopy.pipeline.parse_detail", lambda _:{ "id":"1" })
    detail = task_fetch_detail.apply(args=["1"]).result # pyright: ignore[reportCallIssue]
    assert detail["id"] == "1"

def test_store(tmp_path, monkeypatch):
    monkeypatch.setattr("automopy.storage.OUT", tmp_path)
    res = task_store.apply(args=[[{"id":"1","titulo":"t"}]]).result
    assert res["stored"] == 1
