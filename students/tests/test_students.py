import pytest
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from students.models import Student

@pytest.fixture
def api_client(db):
    client = APIClient()
    user = User.objects.create_user(username="testuser", password="pass123")
    # login to get token
    response = client.post("/api/token/", {"username": "testuser", "password": "pass123"})
    token = response.data["access"]
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
    return client

@pytest.mark.django_db
def test_create_student(api_client):
    payload = {"name": "John123", "age": 22, "grade": "A", "email": "john@example.com"}
    response = api_client.post("/api/students/", payload, format="json")
    assert response.status_code == 201
    assert response.data["name"] == "John123"

@pytest.mark.django_db
def test_get_student(api_client):
    student = Student.objects.create(name="Jane", age=21, grade="B", email="jane@example.com")
    response = api_client.get(f"/api/students/{student.id}/")
    assert response.status_code == 200
    assert response.data["name"] == "Jane"

@pytest.mark.django_db
def test_update_student(api_client):
    student = Student.objects.create(name="Tom", age=20, grade="C", email="tom@example.com")
    payload = {"name": "Tom Updated", "age": 21, "grade": "B", "email": "tom@example.com"}
    response = api_client.put(f"/api/students/{student.id}/", payload, format="json")
    assert response.status_code == 200
    assert response.data["name"] == "Tom Updated"

@pytest.mark.django_db
def test_delete_student(api_client):
    student = Student.objects.create(name="Mark", age=23, grade="A", email="mark@example.com")
    response = api_client.delete(f"/api/students/{student.id}/")
    assert response.status_code == 204
    assert not Student.objects.filter(id=student.id).exists()
