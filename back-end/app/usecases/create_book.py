# app/usecases/create_book.py
from sqlalchemy.orm import Session
from app.models import Book
from app.schemas.book_schema import BookCreate

class CreateBookUseCase:
    def __init__(self, db: Session):
        self.db = db

    def execute(self, title: str, author_id: int, isbn: str, published_year: int):
        new_book = Book(
            title=title,
            author_id=author_id,
            isbn=isbn,
            published_year=published_year
        )
        self.db.add(new_book)
        self.db.commit()
        self.db.refresh(new_book)
        return new_book
