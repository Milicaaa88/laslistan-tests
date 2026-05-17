from src.book import Book


class FavoriteBooks:
    def __init__(self):
        self._books: list[Book] = []

    def add(self, book: Book) -> None:
        if book not in self._books:
            self._books.append(book)

    def remove(self, book: Book) -> None:
        self._books.remove(book)

    def contains(self, book: Book) -> bool:
        return book in self._books

    @property
    def books(self) -> list[Book]:
        return list(self._books)
