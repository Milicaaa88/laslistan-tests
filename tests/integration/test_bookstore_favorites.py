from src.bookstore import BookStore


def test_add_book_then_toggle_makes_it_favorite():
    store = BookStore()
    book = store.addBook("Författare Ett", "Bok Ett")

    store.toggleFavorite(book.id)

    assert store.is_favorite(book.id)
    assert store.favorites.books == [book]


def test_toggle_twice_removes_from_favorites():
    store = BookStore()
    book = store.addBook("Författare Två", "Bok Två")

    store.toggleFavorite(book.id)
    store.toggleFavorite(book.id)

    assert store.favorites.books == []


def test_only_toggled_books_are_favorites():
    store = BookStore()
    first = store.addBook("Författare A", "Bok A")
    second = store.addBook("Författare B", "Bok B")

    store.toggleFavorite(first.id)

    assert store.is_favorite(first.id)
    assert not store.is_favorite(second.id)
    assert store.favorites.books == [first]
