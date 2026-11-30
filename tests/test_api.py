import copy

import pytest
from ninja.testing import TestClient

import app


@pytest.fixture(autouse=True)
def reset_books():
    """The app stores books in memory, so restore them after each test."""
    original = copy.deepcopy(app.BOOKS)
    yield
    app.BOOKS[:] = original


@pytest.fixture
def client():
    return TestClient(app.api)


def test_hello_default(client):
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, world!"}


def test_hello_with_name(client):
    response = client.get("/hello?name=Sam")
    assert response.json() == {"message": "Hello, Sam!"}


def test_list_books(client):
    response = client.get("/books")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_book(client):
    response = client.get("/books/1")
    assert response.status_code == 200
    assert response.json()["title"] == "Dune"


def test_get_missing_book(client):
    response = client.get("/books/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Book not found"}


def test_create_book(client):
    response = client.post("/books", json={"title": "Emma", "author": "Austen"})
    assert response.status_code == 200
    assert response.json() == {"id": 3, "title": "Emma", "author": "Austen"}
    assert len(client.get("/books").json()) == 3


def test_create_book_rejects_bad_input(client):
    response = client.post("/books", json={"title": "No author"})
    assert response.status_code == 422
