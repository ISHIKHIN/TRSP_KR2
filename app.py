refrom fastapi import FastAPI
from models import UserCreate
from products import router as products_router
from auth import router as auth_router
from headers_example import router as headers_router

app = FastAPI(title="Контрольная работа №2")

app.include_router(products_router)
app.include_router(auth_router)
app.include_router(headers_router)

# Задание 3.1
@app.post("/create_user")
async def create_user(user: UserCreate):
    return user.model_dump()