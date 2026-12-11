import platform

import httpx
from fastapi.testclient import TestClient

from main import app
from passenger_wsgi import application

client = TestClient(app)


def test_read_root() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "It works!",
        "python_version": platform.python_version(),
    }


def test_read_demo_default() -> None:
    response = client.get("/demo")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, world!"}


def test_read_demo_with_name() -> None:
    response = client.get("/demo", params={"name": "FastAPI"})
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI!"}


def test_create_demo_item() -> None:
    payload = {"name": "widget", "description": "A demo item"}
    response = client.post("/demo", json=payload)
    assert response.status_code == 201
    assert response.json() == {
        "message": "Item received",
        "item": payload,
    }


def test_passenger_wsgi_root() -> None:
    with httpx.Client(
        transport=httpx.WSGITransport(app=application),
        base_url="http://testserver",
    ) as wsgi_client:
        response = wsgi_client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "It works!",
        "python_version": platform.python_version(),
    }
