from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# Задание 3.1
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: Optional[int] = Field(None, gt=0)
    is_subscribed: Optional[bool] = False