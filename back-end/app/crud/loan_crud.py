from sqlalchemy.orm import Session
from app.models.loan import Loan
from datetime import datetime

def get_loan(db: Session, loan_id: int):
    return db.query(Loan).filter(Loan.id == loan_id).first()

def get_loans(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Loan).offset(skip).limit(limit).all()

def create_loan(db: Session, user_id: int, book_id: int, loan_date: datetime = None, return_date: datetime = None):
    loan = Loan(
        user_id=user_id,
        book_id=book_id,
        loan_date=loan_date if loan_date else datetime.utcnow(),
        return_date=return_date
    )
    db.add(loan)
    db.commit()
    db.refresh(loan)
    return loan

def mark_return(db: Session, loan: Loan, return_date: datetime = None):
    loan.return_date = return_date if return_date else datetime.utcnow()
    db.commit()
    db.refresh(loan)
    return loan

def delete_loan(db: Session, loan: Loan):
    db.delete(loan)
    db.commit()
