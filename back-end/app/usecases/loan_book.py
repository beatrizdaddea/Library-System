from app.crud.loan_crud import create_loan
from datetime import datetime

class LoanBookUseCase:
    def __init__(self, db):
        self.db = db

    def execute(self, user_id, book_id, metadata=None):
        # Aqui você pode verificar se o livro já está emprestado, por exemplo
        return create_loan(
            self.db,
            user_id=user_id,
            book_id=book_id,
            loan_date=datetime.utcnow(),
            metadata=metadata or {}
        )
