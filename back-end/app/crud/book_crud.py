from sqlalchemy.orm import Session
from app.models.book import Book

def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def get_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Book).offset(skip).limit(limit).all()

def create_book(db: Session, title: str, description: str, author_id: int):
    book = Book(title=title, description=description, author_id=author_id)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def update_book(db: Session, book: Book, title: str = None, description: str = None, author_id: int = None):
    if title:
        book.title = title
    if description:
        book.description = description
    if author_id:
        book.author_id = author_id
    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book: Book):
    db.delete(book)
    db.commit()
