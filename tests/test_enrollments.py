import pytest
from fastapi.testclient import TestClient
from main import app
from datetime import date
from services.user_service import users
from services.course_service import courses, enrollments

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_data():
    users.clear()
    courses.clear()
    enrollments.clear()
    yield
    users.clear()
    courses.clear()
    enrollments.clear()

def test_enroll_user():
    client.post("/users/", json={"id": 1, "name": "Alice", "email": "alice@example.com"})
    client.post("/courses/", json={"id": 1, "title": "Python Basics", "description": "Learn Python"})
    response = client.post("/enrollments/", json={"id": 1, "user_id": 1, "course_id": 1, "enrolled_date": str(date.today())})
    assert response.status_code == 200
    assert response.json()["user_id"] == 1