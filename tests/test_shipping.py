from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_shipping_ok():
    response = client.get("/api/shipping/P1")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert data["shipping_method"] == "standard"

def test_get_shipping_not_found(monkeypatch):
    monkeypatch.setattr("app.services.shipping_service.find_by_id", lambda shipping_id: None)
    response = client.get("/api/shipping/NO_EXISTE")
    assert response.status_code == 404
    assert response.json()["detail"] == "Shipping not found"
