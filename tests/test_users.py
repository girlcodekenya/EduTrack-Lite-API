import pytest
from fastapi.testclient import TestClient
from main import app
from services.user_service import users

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_data():
    users.clear()
    yield
    users.clear()

def test_create_user():
    response = client.post("/users/", json={"id": 1, "name": "Alice", "email": "alice@example.com"})
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"