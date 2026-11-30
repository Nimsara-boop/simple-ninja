"""
A tiny single-file Django Ninja app.

Setup:
    pip install django django-ninja

Run:
    python app.py runserver

Then open:
    http://127.0.0.1:8000/api/docs   (interactive docs, try the endpoints here)
    http://127.0.0.1:8000/api/books  (list of books)
"""

import sys

from django.conf import settings
from django.urls import path

# Settings must be configured BEFORE importing ninja
settings.configure(
    DEBUG=True,
    SECRET_KEY="dev-only-not-for-production",
    ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=["*"],
    INSTALLED_APPS=["django.contrib.staticfiles", "ninja"],
    STATIC_URL="/static/",
    TEMPLATES=[
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "APP_DIRS": True,
        }
    ],
)

from ninja import NinjaAPI, Schema  # noqa: E402

api = NinjaAPI(title="Books API")


# Schemas describe the shape of data going in and out
class BookIn(Schema):
    title: str
    author: str


class BookOut(Schema):
    id: int
    title: str
    author: str


# A simple in-memory "database" (resets when the server restarts)
BOOKS = [
    {"id": 1, "title": "Dune", "author": "Frank Herbert"},
    {"id": 2, "title": "Neuromancer", "author": "William Gibson"},
]


@api.get("/hello")
def hello(request, name: str = "world"):
    return {"message": f"Hello, {name}!"}


@api.get("/books", response=list[BookOut])
def list_books(request):
    return BOOKS


@api.get("/books/{book_id}", response={200: BookOut, 404: dict})
def get_book(request, book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            return 200, book
    return 404, {"detail": "Book not found"}


@api.post("/books", response=BookOut)
def create_book(request, payload: BookIn):
    book = {"id": len(BOOKS) + 1, **payload.dict()}
    BOOKS.append(book)
    return book


urlpatterns = [path("api/", api.urls)]


if __name__ == "__main__":
    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)
