from app.crud.book_crud import create_book
from app.external.koha_api import fetch_book_metadata  # integração externa

class CreateBookUseCase:
    def __init__(self, db):
        self.db = db

    def execute(self, title, description, author_id, metadata=None):
        # Consulta dados externos, ex.: tags, classificação
        external_metadata = fetch_book_metadata(title)
        final_metadata = {**external_metadata, **(metadata or {})}

        return create_book(self.db, title, description, author_id, final_metadata)
