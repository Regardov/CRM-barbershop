from app.database.models.service import Service
from app.repositories.service import ServiceRepository
from app.schemas.service import (
    ServiceCreate,
    ServiceUpdate,
)


class ServiceService:
    """
    Бизнес-логика работы с услугами.
    """

    def __init__(
        self,
        repository: ServiceRepository,
    ):
        self.repository = repository

    async def create(
        self,
        data: ServiceCreate,
    ) -> Service:
        """
        Создание услуги.
        """

        return await self.repository.create(
            name=data.name,
            description=data.description,
            price=data.price,
            duration_minutes=data.duration_minutes,
        )

    async def get_by_id(
        self,
        service_id: int,
    ) -> Service:
        """
        Получение услуги.

        Если услуги нет — выбрасываем ошибку.
        """

        service = await self.repository.get_by_id(
            service_id
        )

        if service is None:
            raise ValueError(
                "Service not found"
            )

        return service

    async def get_all(self) -> list[Service]:
        """
        Получение всех услуг.
        """

        return await self.repository.get_all()

    async def update(
        self,
        service_id: int,
        data: ServiceUpdate,
    ) -> Service:
        """
        Обновление услуги.
        """

        service = await self.get_by_id(
            service_id
        )

        update_data = data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(service, field, value)

        await self.repository.session.flush()

        return service

    async def delete(
        self,
        service_id: int,
    ) -> None:
        """
        Удаление услуги.
        """

        service = await self.get_by_id(
            service_id
        )

        await self.repository.delete(service)