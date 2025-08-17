from app.models.users import User
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.db import get_db_session
from app.modules.auth.functions import register_user, UserRegister

auth = APIRouter(prefix="/auth", tags=["auth"])

@auth.post("/register")
async def register(user_data: UserRegister, db: AsyncSession = Depends(get_db_session)):
    """Регистрация нового пользователя"""
    return await register_user(db, user_data)
