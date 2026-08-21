from collections.abc import AsyncGenerator

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)


class Settings(BaseSettings):
    """
    Настройки приложения.

    Значения будут автоматически загружаться из .env.
    """

    DATABASE_URL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()


# Создаём асинхронный движок SQLAlchemy.
#
# engine отвечает за соединение нашего приложения
# с PostgreSQL.
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,
)


# Фабрика асинхронных сессий.
#
# Через AsyncSession мы будем выполнять SQL-запросы:
#
# SELECT
# INSERT
# UPDATE
# DELETE
#
async_session_maker = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency для FastAPI.

    Каждый запрос к API сможет получить собственную
    AsyncSession и после завершения запроса автоматически
    закрыть её.
    """

    async with async_session_maker() as session:
        yield session