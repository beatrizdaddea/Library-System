from sqlalchemy.orm import Session
from app.models.author import Author

def get_author(db: Session, author_id: int):
    return db.query(Author).filter(Author.id == author_id).first()

def get_authors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Author).offset(skip).limit(limit).all()

def create_author(db: Session, name: str, biography: str = None, extra_info: dict = None):
    author = Author(
        name=name,
        biography=biography,
        extra_info=extra_info
    )
    db.add(author)
    db.commit()
    db.refresh(author)
    return author


def update_author(db: Session, author: Author, name: str = None, biography: str = None, extra_info: dict = None):
    if name:
        author.name = name
    if biography:
        author.biography = biography
    if extra_info:
        author.extra_info = extra_info
    db.commit()
    db.refresh(author)
    return author

def delete_author(db: Session, author: Author):
    db.delete(author)
    db.commit()
