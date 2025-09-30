from fastapi.testclient import TestClient
from main import app
from datetime import date

client = TestClient(app)

def test_enroll_user():
    client.post("/users/", json={"id": 1, "name": "Alice", "email": "alice@example.com"})
    client.post("/courses/", json={"id": 1, "title": "Python Basics", "description": "Learn Python"})
    response = client.post("/enrollments/", json={"id": 1, "user_id": 1, "course_id": 1, "enrolled_date": str(date.today())})
    assert response.status_code == 200
    assert response.json()["user_id"] == 1
