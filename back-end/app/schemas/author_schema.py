from pydantic import BaseModel
from typing import Optional, Dict

class AuthorCreate(BaseModel):
    name: str
    biography: Optional[str] = None
    extra_info: Optional[Dict] = None

class AuthorRead(BaseModel):
    id: int
    name: str
    biography: Optional[str] = None
    extra_info: Optional[Dict] = None 

    class Config:
        orm_mode = True
