# Импорты встроенных библиотек
import logging
from datetime import datetime
from typing import Optional

# Импорты внешних модулей
from sqlalchemy import String, cast
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

# Импорты внешних модулей
from app.models.user import User

logger = logging.getLogger(__name__)

# Функция для получения telegram_id пользователя
async def get_user_by_telegram_id(session: AsyncSession, telegram_id: str) -> Optional[User]:
    """Вернет User или None"""
    result = await session.execute(
        select(User).where(User.telegram_id == cast(telegram_id, String))
    )
    user = result.scalars().first()
    logger.debug('get_user_by_telegram_id: found=%s telegram_id=%s', bool(user), telegram_id)
    return user

# Функция для создания нового пользователя
async def create_user(session: AsyncSession, telegram_id: str, username: str, created_at: datetime) -> User:
    """Создает нового пользователя"""
    user = User(telegram_id=str(telegram_id), username=username, created_at=created_at)
    session.add(user)
    await session.commit()
    await session.refresh(user)
    logger.info('create_user: id=%s telegram_id=%s username=%s', user.id_user, user.telegram_id,
                user.username)
    return user
