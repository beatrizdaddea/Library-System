from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.author_schema import AuthorCreate, AuthorRead
from app.usecases.create_author import CreateAuthorUseCase
from app.database import get_db

router = APIRouter(prefix="/authors")

@router.post("/", response_model=AuthorRead)
def create_author_endpoint(author: AuthorCreate, db: Session = Depends(get_db)):
    usecase = CreateAuthorUseCase(db)
    return usecase.execute(
        name=author.name,
        biography=author.biography,
        extra_info=author.extra_info,
    )
