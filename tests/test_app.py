import pytest

from app.main import create_app


@pytest.fixture
def client():
    # A fresh app for every test, so tests don't affect each other.
    return create_app().test_client()


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_list_starts_empty(client):
    assert client.get("/todos").get_json() == []


def test_create_todo(client):
    res = client.post("/todos", json={"title": "Learn CI/CD"})
    assert res.status_code == 201
    assert res.get_json() == {"id": 1, "title": "Learn CI/CD", "done": False}


def test_create_requires_title(client):
    assert client.post("/todos", json={}).status_code == 400
    assert client.post("/todos", json={"title": "   "}).status_code == 400


def test_get_todo(client):
    client.post("/todos", json={"title": "Learn Docker"})
    res = client.get("/todos/1")
    assert res.status_code == 200
    assert res.get_json()["title"] == "Learn Docker"


def test_get_missing_todo(client):
    assert client.get("/todos/99").status_code == 404


def test_update_todo(client):
    client.post("/todos", json={"title": "Learn Terraform"})
    res = client.patch("/todos/1", json={"done": True})
    assert res.status_code == 200
    assert res.get_json()["done"] is True


def test_delete_todo(client):
    client.post("/todos", json={"title": "Learn Kubernetes"})
    assert client.delete("/todos/1").status_code == 204
    assert client.get("/todos/1").status_code == 404
