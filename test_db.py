import asyncio

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from app.database.database import settings


async def test_connection():
    # Создаём SQLAlchemy engine используя
    # тот же DATABASE_URL, который использует наше приложение.
    engine = create_async_engine(
        settings.DATABASE_URL,
        echo=True,
    )

    try:
        # Пытаемся установить соединение с PostgreSQL.
        async with engine.connect() as connection:

            # Выполняем простой SQL-запрос.
            result = await connection.execute(
                text("SELECT 1")
            )

            # Получаем результат.
            print("Результат:", result.scalar())

            print("Подключение к PostgreSQL успешно!")

    except Exception as error:
        print("Ошибка подключения:")
        print(type(error).__name__)
        print(error)

    finally:
        # Закрываем engine.
        await engine.dispose()


asyncio.run(test_connection())