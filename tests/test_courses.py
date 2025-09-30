from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_course():
    response = client.post("/courses/", json={"id": 1, "title": "Python Basics", "description": "Learn Python"})
    assert response.status_code == 200
    assert response.json()["title"] == "Python Basics"
