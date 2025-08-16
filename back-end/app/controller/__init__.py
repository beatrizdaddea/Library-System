from fastapi import FastAPI

# Importa os routers dos controllers
from app.controller.user_controller import router as user_router
from app.controller.book_controller import router as book_router
from app.controller.author_controller import router as author_router
from app.controller.loan_controller import router as loan_router

app = FastAPI(title="Library System API")

# Inclui os routers na aplicação
app.include_router(user_router)
app.include_router(book_router)
app.include_router(author_router)
app.include_router(loan_router)
