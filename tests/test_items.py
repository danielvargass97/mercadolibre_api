from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_item_ok():
    response = client.get("/api/items/MLA1009")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["id"] == "MLA1009"

def test_get_item_not_found():
    response = client.get("/api/items/NO_EXISTE")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"

def test_get_all_items_ok():
    response = client.get("/api/items")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_get_all_items_not_found(monkeypatch):
    monkeypatch.setattr("app.services.item_service.get_all_items", lambda: [])
    response = client.get("/api/items")
    assert response.status_code == 404
    assert response.json()["detail"] == "No items found"

def test_get_items_by_seller_ok():
    response = client.get("/api/items/seller/S1?limit=2&offset=0")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_get_items_by_seller_not_found(monkeypatch):
    monkeypatch.setattr("app.services.item_service.get_items_by_seller", lambda seller_id, limit, offset: [])
    response = client.get("/api/items/seller/NO_EXISTE")
    assert response.status_code == 404
    assert response.json()["detail"] == "No items found for this seller"