from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class LoanCreate(BaseModel):
    user_id: int
    book_id: int
    loan_date: Optional[datetime] = None
    return_date: Optional[datetime] = None

class LoanRead(BaseModel):
    id: int
    user_id: int
    book_id: int
    loan_date: Optional[datetime] = None
    return_date: Optional[datetime] = None

    class Config:
        orm_mode = True
