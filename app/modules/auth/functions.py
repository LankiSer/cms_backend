from app.models.users import User
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.db import DatabaseManager
from pydantic import BaseModel

DataBase = DatabaseManager

# Модель для данных регистрации
class UserRegister(BaseModel):
    username: str
    email: str
    password: str

async def register_user(db, user_data: UserRegister):
    print("Полученные данные:", user_data)
    print("Username:", user_data.username)
    print("Email:", user_data.email)
    print("Password:", user_data.password)
    
    return {
        "message": "Пользователь зарегистрирован успешно",
        "user": {
            "username": user_data.username,
            "email": user_data.email
        }
    }

