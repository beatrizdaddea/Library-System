from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.user_schema import UserCreate, UserRead
from app.usecases.create_user import CreateUserUseCase
from app.database import get_db

router = APIRouter(prefix="/users")

@router.post("/create-user", response_model=UserRead)
def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)):
    usecase = CreateUserUseCase(db)
    return usecase.execute(
        name=user.name,
        email=user.email,
        password=user.password,
        role=user.role
    )
