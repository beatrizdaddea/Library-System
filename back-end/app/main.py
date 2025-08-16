from fastapi import FastAPI
from app.database import Base, engine, get_db

# Importa os models para criar as tabelas
from app.models import User, Author, Book, Loan

# Importa os routers
from app.controller.user_controller import router as user_router
from app.controller.book_controller import router as book_router
from app.controller.author_controller import router as author_router
from app.controller.loan_controller import router as loan_router


# Cria o app FastAPI
app = FastAPI(title="Library System API")

# Cria as tabelas no banco
Base.metadata.create_all(bind=engine)

# Inclui os routers
app.include_router(user_router)
app.include_router(book_router)
app.include_router(author_router)
app.include_router(loan_router)

@app.get("/")
def root():
    return {"message": "API da biblioteca rodando! Banco de dados inicializado com sucesso."}
