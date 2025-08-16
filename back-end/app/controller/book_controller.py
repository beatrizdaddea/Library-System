from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.book_schema import BookCreate, BookRead
from app.usecases.create_book import CreateBookUseCase
from app.database import get_db

router = APIRouter(prefix="/books")

@router.post("/", response_model=BookRead)
def create_book_endpoint(book: BookCreate, db: Session = Depends(get_db)):
    usecase = CreateBookUseCase(db)
    return usecase.execute(
        title=book.title,
        description=book.description,
        author_id=book.author_id,
        metadata=book.metadata
    )
