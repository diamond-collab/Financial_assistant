# Импорты встроенных библиотек
from typing import AsyncGenerator

# Импорты внешних библиотек
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

# Импорты внешних модулей
from app.core.config import DATABASE


engine = create_async_engine(DATABASE, echo=True)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Функция для получения сессии (используется в FastAPI/боте)
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session
