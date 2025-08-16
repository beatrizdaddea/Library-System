from sqlalchemy import Column, Integer, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database import Base
import enum
from datetime import datetime

from enum import Enum

class LoanStatus(str, Enum):
    BORROWED = "borrowed"
    RETURNED = "returned"

class Loan(Base):
    __tablename__ = "loans"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    book_id = Column(Integer, ForeignKey("books.id"))
    loan_date = Column(DateTime, default=datetime.utcnow)
    return_date = Column(DateTime, nullable=True)
    
    user = relationship("User", back_populates="loans")
    book = relationship("Book", back_populates="loans")
