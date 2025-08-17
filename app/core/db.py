import asyncio
from typing import AsyncGenerator, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import text
import os
from dotenv import load_dotenv
from app.core.config import config

# Настройки подключения к базе данных
DATABASE_URL = config.DATABASE_URL

# Создание асинхронного движка
engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # Логирование SQL запросов
    pool_size=5,
    max_overflow=10
)

# Создание фабрики сессий
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=True
)

Base = declarative_base()

class DatabaseManager:
    def __init__(self):
        self.session: AsyncSession = None
    
    async def __aenter__(self):
        """Асинхронный контекстный менеджер для входа"""
        await self.open_connection()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Асинхронный контекстный менеджер для выхода"""
        await self.close_connection()
    
    async def open_connection(self):
        """Открытие подключения к базе данных"""
        if not self.session:
            self.session = AsyncSessionLocal()
    
    async def close_connection(self):
        """Закрытие подключения к базе данных"""
        if self.session:
            await self.session.close()
            self.session = None
    
    async def execute_query(self, query: str, params: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Выполнение SQL запроса"""
        if not self.session:
            await self.open_connection()
        
        try:
            result = await self.session.execute(text(query), params or {})
            await self.session.commit()
            
            if result.returns_rows:
                return [dict(row._mapping) for row in result.fetchall()]
            return []
        except Exception as e:
            await self.session.rollback()
            raise e
    
    async def execute_many(self, query: str, params_list: List[Dict[str, Any]]) -> None:
        """Выполнение множественных запросов"""
        if not self.session:
            await self.open_connection()
        
        try:
            for params in params_list:
                await self.session.execute(text(query), params)
            await self.session.commit()
        except Exception as e:
            await self.session.rollback()
            raise e

# Функция для получения сессии базы данных
async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency для FastAPI для получения сессии БД"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

# Создание таблиц
async def create_tables():
    """Создание всех таблиц"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Удаление таблиц
async def drop_tables():
    """Удаление всех таблиц"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
