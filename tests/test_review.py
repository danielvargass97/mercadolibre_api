from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_reviews_ok():
    response = client.get("/api/reviews/MLA1009")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_get_reviews_not_found(monkeypatch):
    monkeypatch.setattr("app.services.review_service.find_by_product_id", lambda item_id: [])
    response = client.get("/api/reviews/NO_EXISTE")
    assert response.status_code == 404
    assert response.json()["detail"] == "No reviews found for this item"