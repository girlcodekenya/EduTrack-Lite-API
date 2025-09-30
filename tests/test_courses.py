import pytest
from fastapi.testclient import TestClient
from main import app
from services.course_service import courses

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_data():
    courses.clear()
    yield
    courses.clear()

def test_create_course():
    response = client.post("/courses/", json={"id": 1, "title": "Python Basics", "description": "Learn Python"})
    assert response.status_code == 200
    assert response.json()["title"] == "Python Basics"