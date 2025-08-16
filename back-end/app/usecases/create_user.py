from app.crud.user_crud import create_user
from app.external.koha_api import check_user_exists_in_koha  # exemplo de integração externa
from passlib.hash import bcrypt  # para hash de senha

class CreateUserUseCase:
    def __init__(self, db):
        self.db = db

    def execute(self, name: str, email: str, password: str, role: str, preferences: dict = None):
        # 1. Verifica se o usuário já existe no Koha (opcional)
        if check_user_exists_in_koha(email):
            raise Exception("Usuário já existe no Koha")

        # 2. Hash da senha
        password_hash = bcrypt.hash(password)

        # 3. Cria usuário local via CRUD
        user = create_user(
            db=self.db,
            name=name,
            email=email,
            password_hash=password_hash,
            role=role
        )

        # 4. Armazena preferências ou histórico local (campos extras)
        if preferences:
            user.preferences = preferences
            self.db.commit()
            self.db.refresh(user)

        return user
