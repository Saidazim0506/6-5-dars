from django.shortcuts import render, get_object_or_404
from .models import Book, Genre

def index(request, genre_id=None):
    genres = Genre.objects.all()
    books = Book.objects.all()

    if genre_id:
        books = books.filter(genre_id=genre_id)

    context = {
        "genres": genres,
        "books": books
    }

    return render(request, "bookstore/index.html", context=context)


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "book_detail.html", {"book": book})
