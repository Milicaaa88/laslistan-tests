import pytest

from src.book import Book
from src.favorite_books import FavoriteBooks


@pytest.fixture
def sample_book():
    return Book(1, "Författare", "Bok")


@pytest.fixture
def favorites():
    return FavoriteBooks()


def test_add_book_to_empty_list(favorites, sample_book):
    favorites.add(sample_book)
    assert favorites.books == [sample_book]


def test_add_does_not_duplicate(favorites, sample_book):
    favorites.add(sample_book)
    favorites.add(sample_book)
    assert len(favorites.books) == 1


def test_remove_existing_book(favorites, sample_book):
    favorites.add(sample_book)
    favorites.remove(sample_book)
    assert favorites.books == []


def test_remove_missing_book_raises(favorites, sample_book):
    with pytest.raises(ValueError):
        favorites.remove(sample_book)
