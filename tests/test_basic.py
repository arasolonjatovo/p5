from fastapi.testclient import TestClient

from p5.main import app


client = TestClient(app)


def test_root_returns_api_status():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "API Running"}


def test_health_returns_ok():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "OK"}