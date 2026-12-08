import pytest
from fastapi.testclient import TestClient

from app.main import app, reset_storage

client = TestClient(app)

SAMPLE = {"name": "Ноутбук", "description": "Lenovo", "price": 25000.0, "quantity": 2}


@pytest.fixture(autouse=True)
def clean_storage():
    reset_storage()
    yield
    reset_storage()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_list_empty():
    r = client.get("/api/items")
    assert r.status_code == 200
    assert r.json() == []


def test_create_item():
    r = client.post("/api/items", json=SAMPLE)
    assert r.status_code == 201
    body = r.json()
    assert body["id"] == 1
    assert body["name"] == SAMPLE["name"]


def test_create_invalid_returns_422():
    r = client.post("/api/items", json={"name": "", "price": -5})
    assert r.status_code == 422


def test_get_item():
    client.post("/api/items", json=SAMPLE)
    r = client.get("/api/items/1")
    assert r.status_code == 200
    assert r.json()["price"] == SAMPLE["price"]


def test_get_missing_returns_404():
    assert client.get("/api/items/999").status_code == 404


def test_update_item():
    client.post("/api/items", json=SAMPLE)
    r = client.put("/api/items/1", json={**SAMPLE, "name": "Планшет"})
    assert r.status_code == 200
    assert r.json()["name"] == "Планшет"


def test_update_missing_returns_404():
    assert client.put("/api/items/42", json=SAMPLE).status_code == 404


def test_delete_item():
    client.post("/api/items", json=SAMPLE)
    assert client.delete("/api/items/1").status_code == 204
    assert client.get("/api/items/1").status_code == 404


def test_delete_missing_returns_404():
    assert client.delete("/api/items/7").status_code == 404


def test_openapi_available():
    r = client.get("/openapi.json")
    assert r.status_code == 200
    assert "/api/items" in r.json()["paths"]
