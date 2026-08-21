from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

from app.database.database import settings
from app.database.models import Base

# Загружаем настройки Alembic.
config = context.config

# Alembic умеет настраивать logging через alembic.ini.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# ---------------------------------------------------------
# Самая важная строка:
#
# Base.metadata содержит информацию обо всех наших моделях:
#
# User
# Master
# Service
# Booking
# WorkSchedule
#
# Alembic сравнит эту metadata с текущей БД и поймёт,
# какие изменения нужно сделать.
# ---------------------------------------------------------
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """
    Запуск миграций в offline-режиме.

    В этом режиме Alembic не устанавливает реальное
    соединение с PostgreSQL, а только генерирует SQL.
    """

    context.configure(
        url=settings.DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={
            "paramstyle": "named",
        },
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """
    Настраивает Alembic для конкретного соединения
    и запускает миграции.
    """

    context.configure(
        connection=connection,
        target_metadata=target_metadata,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """
    Запускает миграции через асинхронный SQLAlchemy engine.
    """

    # Создаём async engine непосредственно из URL,
    # который находится в .env.
    connectable = async_engine_from_config(
        {
            "sqlalchemy.url": settings.DATABASE_URL,
        },
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(
            do_run_migrations
        )

    await connectable.dispose()


def run_migrations_online() -> None:
    """
    Запуск миграций в обычном режиме.

    Alembic запускается синхронно, но внутри
    использует наш async SQLAlchemy engine.
    """

    import asyncio

    asyncio.run(
        run_async_migrations()
    )


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()