from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.loan_schema import LoanCreate, LoanRead
from app.usecases.loan_book import LoanBookUseCase
from app.database import get_db

router = APIRouter(prefix="/loans")

@router.post("/", response_model=LoanRead)
def loan_book_endpoint(loan: LoanCreate, db: Session = Depends(get_db)):
    usecase = LoanBookUseCase(db)
    return usecase.execute(
        user_id=loan.user_id,
        book_id=loan.book_id,
        metadata=loan.metadata
    )
