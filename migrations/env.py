from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
from app.db.base import Base # <-- твои модели
from app.models.user import User
from app.core.config import DATABASE  # если у тебя есть конфиг

# Этот объект позволяет Alembic логировать
fileConfig(context.config.config_file_name)

# Получаем URL базы данных
config = context.config
config.set_main_option(
    "sqlalchemy.url",
    DATABASE.replace("+asyncpg", "")
)

target_metadata = Base.metadata


def run_migrations_offline():
    """Запускаем миграции без подключения к БД (генерация SQL)"""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Запускаем миграции с подключением к БД"""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()