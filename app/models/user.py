# Импорты встроенных библиотек
from datetime import datetime, timezone

# Импорты внешних библиотек
from sqlalchemy import Column, Integer, String, DateTime

# Импорты внешних модулей
from app.db.base import Base

class User(Base):
    __tablename__ = 'users'

    id_user = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(String, unique=True, nullable=False, index=True)
    username = Column(String(20), unique=True, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'User id={self.id_user} telegram_id={self.telegram_id} username={self.username}'
