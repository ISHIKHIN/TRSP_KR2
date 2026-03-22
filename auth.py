from fastapi import APIRouter, HTTPException, Response, Request, Cookie, status
from pydantic import BaseModel
from itsdangerous import URLSafeTimedSerializer, SignatureExpired, BadSignature
import uuid
import time

router = APIRouter()

SECRET_KEY = "your-secret-key-change-in-production"
serializer = URLSafeTimedSerializer(SECRET_KEY)


class LoginRequest(BaseModel):
    username: str
    password: str


# Задание 5.1, 5.2, 5.3
@router.post("/login")
async def login(login_data: LoginRequest, response: Response):
    if login_data.username == "user123" and login_data.password == "password123":
        user_id = str(uuid.uuid4())
        timestamp = int(time.time())
        token_data = f"{user_id}.{timestamp}"
        signature = serializer.dumps(token_data)
        response.set_cookie(
            key="session_token",
            value=signature,
            httponly=True,
            max_age=300,
            secure=False
        )
        return {"message": "Login successful"}
    raise HTTPException(status_code=401, detail="Invalid credentials")


# Задание 5.1, 5.2, 5.3
@router.get("/user")
@router.get("/profile")
async def get_profile(request: Request, response: Response, session_token: str = Cookie(None)):
    if not session_token:
        raise HTTPException(status_code=401, detail="Unauthorized")

    try:
        token_data = serializer.loads(session_token, max_age=300)
        parts = token_data.split('.')
        if len(parts) != 3:
            raise HTTPException(status_code=401, detail="Invalid session")

        user_id, stored_timestamp_str = parts[0], parts[1]
        stored_timestamp = int(stored_timestamp_str)
        current_timestamp = int(time.time())
        elapsed = current_timestamp - stored_timestamp

        # Проверка подписи и целостности
        if elapsed > 300:
            raise HTTPException(status_code=401, detail="Session expired")

        # Обновление куки по правилам задания 5.3
        if elapsed >= 180:
            new_timestamp = current_timestamp
            new_token_data = f"{user_id}.{new_timestamp}"
            new_signature = serializer.dumps(new_token_data)
            response.set_cookie(
                key="session_token",
                value=new_signature,
                httponly=True,
                max_age=300,
                secure=False
            )

        return {
            "user_id": user_id,
            "username": "user123",
            "message": "Profile information"
        }

    except (SignatureExpired, BadSignature, ValueError):
        raise HTTPException(status_code=401, detail="Invalid session")