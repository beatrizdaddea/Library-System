from sqlalchemy.orm import Session
from app.models import Author

class CreateAuthorUseCase:
    def __init__(self, db: Session):
        self.db = db

    def execute(self, name: str, biography: str = None, extra_info: dict = None):
        author = Author(
            name=name,
            biography=biography,
            extra_info=extra_info
        )
        self.db.add(author)
        self.db.commit()
        self.db.refresh(author)
        return author
