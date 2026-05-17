import pytest

from src.bookstore import BookStore


@pytest.fixture
def store():
    return BookStore()


def test_add_book_returns_book_with_id(store):
    book = store.addBook("Författare Ett", "Bok Ett")
    assert book.id == 1
    assert book.author == "Författare Ett"
    assert book.title == "Bok Ett"


def test_add_book_appends_to_catalog(store):
    store.addBook("Författare A", "Bok A")
    store.addBook("Författare B", "Bok B")
    assert len(store.books) == 2
    assert store.books[1].title == "Bok B"


def test_toggle_favorite_adds_book(store):
    book = store.addBook("Författare", "Bok")
    assert store.toggleFavorite(book.id) is True
    assert store.is_favorite(book.id)


def test_toggle_favorite_removes_book(store):
    book = store.addBook("Författare", "Bok")
    store.toggleFavorite(book.id)
    assert store.toggleFavorite(book.id) is False
    assert not store.is_favorite(book.id)


def test_toggle_favorite_unknown_id_raises(store):
    with pytest.raises(ValueError):
        store.toggleFavorite(999)
