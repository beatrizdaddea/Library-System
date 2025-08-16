from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    koha_id = Column(Integer, unique=True, nullable=True)  # ID do Koha
    title = Column(String, nullable=False)
    author_id = Column(Integer, nullable=False)
    loans = relationship("Loan", back_populates="book")