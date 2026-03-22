from fastapi import APIRouter, Header, Request, Response
from pydantic import BaseModel
from datetime import datetime
import re

router = APIRouter()


# Задание 5.4
class CommonHeaders(BaseModel):
    user_agent: str = Header(..., alias="User-Agent")
    accept_language: str = Header(..., alias="Accept-Language")

    def validate_accept_language(cls, v):
        # Простая валидация формата Accept-Language
        pattern = r'^[a-z]{2}(-[A-Z]{2})?(,[a-z]{2}(-[A-Z]{2})?;q=[0-9]\.[0-9])*$|^[a-z]{2}(-[A-Z]{2})?(,[a-z]{2}(-[A-Z]{2})?;q=[0-9]\.[0-9])*,?$'
        if not re.match(pattern, v) and v != "*":
            raise ValueError("Invalid Accept-Language format")
        return v


# Задание 5.4, 5.5
@router.get("/headers")
async def get_headers(headers: CommonHeaders):
    return {
        "User-Agent": headers.user_agent,
        "Accept-Language": headers.accept_language
    }


# Задание 5.4, 5.5
@router.get("/info")
async def get_info(headers: CommonHeaders, response: Response):
    response.headers["X-Server-Time"] = datetime.utcnow().isoformat()
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": headers.user_agent,
            "Accept-Languag[e": headers.accept_language
        }
    }