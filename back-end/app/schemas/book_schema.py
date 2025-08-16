from pydantic import BaseModel
from typing import Optional

class BookCreate(BaseModel):
    title: str
    description: Optional[str] = None
    author_id: int

class BookRead(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    author_id: int

    class Config:
        orm_mode = True
