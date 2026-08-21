from app.database.models.master import Master
from app.repositories.master import MasterRepository
from app.schemas.master import MasterCreate, MasterUpdate


class MasterService:
    """
    Здесь находится бизнес-логика работы с мастерами.

    Service не должен самостоятельно писать SQL.
    Для этого он использует Repository.
    """

    def __init__(
        self,
        repository: MasterRepository,
    ):
        self.repository = repository

    async def create(
        self,
        data: MasterCreate,
    ) -> Master:
        """
        Создаёт мастера.
        """

        # Пока бизнес-логика простая:
        # просто передаём данные Repository.
        master = await self.repository.create(
            name=data.name,
            description=data.description,
        )

        return master

    async def get_by_id(
        self,
        master_id: int,
    ) -> Master:
        """
        Получает мастера.

        Если мастер не найден — выбрасываем ошибку.
        """

        master = await self.repository.get_by_id(
            master_id
        )

        if master is None:
            raise ValueError(
                "Master not found"
            )

        return master

    async def get_all(self) -> list[Master]:
        """
        Получает список всех мастеров.
        """

        return await self.repository.get_all()

    async def update(
        self,
        master_id: int,
        data: MasterUpdate,
    ) -> Master:
        """
        Обновляет мастера.
        """

        master = await self.get_by_id(
            master_id
        )

        # model_dump(exclude_unset=True)
        # возвращает только те поля,
        # которые пользователь действительно передал.
        update_data = data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(master, field, value)

        await self.repository.session.flush()

        return master

    async def delete(
        self,
        master_id: int,
    ) -> None:
        """
        Удаляет мастера.
        """

        master = await self.get_by_id(
            master_id
        )

        await self.repository.delete(master)