from typing import List, Optional
from ..models.book import Book


class BookService:
    @staticmethod
    def get_all_books(dbsession) -> List[Book]:
        return dbsession.query(Book).filter(Book.is_active == True).all()

    @staticmethod
    def get_book_by_id(dbsession, book_id: int) -> Optional[Book]:
        return dbsession.get(Book, book_id)

    @staticmethod
    def get_book_by_isbn(dbsession, isbn: str) -> Optional[Book]:
        return dbsession.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def create_book(dbsession, data: dict) -> Book:
        book = Book(**data)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def update_book(dbsession, book: Book, data: dict) -> Book:
        for field, value in data.items():
            setattr(book, field, value)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def delete_book(dbsession, book: Book) -> None:
        book.is_active = False
        dbsession.add(book)
        dbsession.flush()