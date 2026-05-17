from src.book import Book
from src.favorite_books import FavoriteBooks


class BookStore:
    def __init__(self):
        self._books: list[Book] = []
        self._favorites = FavoriteBooks()
        self._next_id = 1

    @property
    def books(self) -> list[Book]:
        return list(self._books)

    @property
    def favorites(self) -> FavoriteBooks:
        return self._favorites

    def addBook(self, author: str, title: str) -> Book:
        book = Book(self._next_id, author, title)
        self._next_id += 1
        self._books.append(book)
        return book

    def get_book(self, book_id: int) -> Book:
        for book in self._books:
            if book.id == book_id:
                return book
        raise ValueError(f"No book with id {book_id}")

    def toggleFavorite(self, book_id: int) -> bool:
        book = self.get_book(book_id)
        if self._favorites.contains(book):
            self._favorites.remove(book)
            return False
        self._favorites.add(book)
        return True

    def is_favorite(self, book_id: int) -> bool:
        return self._favorites.contains(self.get_book(book_id))
