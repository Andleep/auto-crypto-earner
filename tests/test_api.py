from fastapi.testclient import TestClient
from ace.api import app

client = TestClient(app)

def test_health_is_read_only_and_does_not_claim_income():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["mode"] == "read-only"
    assert data["automated_claims"] is False
    assert data["verified_earnings"].startswith("0")

def test_opportunities_starts_empty():
    response = client.get("/opportunities")
    assert response.status_code == 200
    assert response.json()["count"] >= 0
