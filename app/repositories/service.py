from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models.service import Service


class ServiceRepository:
    """
    Repository отвечает за непосредственную работу
    с таблицей services.
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        name: str,
        description: str | None,
        price: Decimal,
        duration_minutes: int,
    ) -> Service:
        """
        Создаёт новую услугу.
        """

        service = Service(
            name=name,
            description=description,
            price=price,
            duration_minutes=duration_minutes,
        )

        self.session.add(service)

        # Отправляем INSERT в БД,
        # но пока не делаем commit.
        await self.session.flush()

        return service

    async def get_by_id(
        self,
        service_id: int,
    ) -> Service | None:
        """
        Получает услугу по ID.
        """

        result = await self.session.execute(
            select(Service).where(
                Service.id == service_id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(self) -> list[Service]:
        """
        Получает все услуги.
        """

        result = await self.session.execute(
            select(Service)
        )

        return list(result.scalars().all())

    async def delete(
        self,
        service: Service,
    ) -> None:
        """
        Удаляет услугу.
        """

        await self.session.delete(service)