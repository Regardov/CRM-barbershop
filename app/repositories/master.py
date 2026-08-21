from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.master import Master


class MasterRepository:
    """
    Repository отвечает исключительно за работу
    с таблицей masters.

    Здесь НЕ должно быть бизнес-логики.
    Здесь только запросы к БД.
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        name: str,
        description: str | None = None,
    ) -> Master:
        """
        Создаёт нового мастера.
        """

        master = Master(
            name=name,
            description=description,
        )

        # Добавляем объект в текущую транзакцию.
        self.session.add(master)

        # Отправляем INSERT в PostgreSQL.
        await self.session.flush()

        # После flush PostgreSQL уже назначил id.
        return master

    async def get_by_id(
        self,
        master_id: int,
    ) -> Master | None:
        """
        Получает мастера по ID.
        """

        result = await self.session.execute(
            select(Master).where(
                Master.id == master_id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(self) -> list[Master]:
        """
        Получает всех мастеров.
        """

        result = await self.session.execute(
            select(Master)
        )

        return list(result.scalars().all())

    async def delete(
        self,
        master: Master,
    ) -> None:
        """
        Удаляет мастера.
        """

        await self.session.delete(master)