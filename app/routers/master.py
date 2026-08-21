from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.database import get_session
from app.repositories.master import MasterRepository
from app.schemas.master import (
    MasterCreate,
    MasterResponse,
    MasterUpdate,
)
from app.services.master import MasterService


router = APIRouter(
    prefix="/masters",
    tags=["Masters"],
)


def get_master_service(
    session: AsyncSession = Depends(get_session),
) -> MasterService:
    """
    Dependency, которая создаёт MasterService.

    Цепочка:

    FastAPI
       ↓
    get_session()
       ↓
    MasterRepository
       ↓
    MasterService
    """

    repository = MasterRepository(
        session
    )

    return MasterService(
        repository
    )


@router.post(
    "/",
    response_model=MasterResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_master(
    data: MasterCreate,
    service: MasterService = Depends(
        get_master_service
    ),
):
    """
    POST /masters/

    Создание нового мастера.
    """

    master = await service.create(data)

    # Завершаем транзакцию.
    await service.repository.session.commit()

    return master


@router.get(
    "/",
    response_model=list[MasterResponse],
)
async def get_masters(
    service: MasterService = Depends(
        get_master_service
    ),
):
    """
    GET /masters/

    Получение всех мастеров.
    """

    return await service.get_all()


@router.get(
    "/{master_id}",
    response_model=MasterResponse,
)
async def get_master(
    master_id: int,
    service: MasterService = Depends(
        get_master_service
    ),
):
    """
    GET /masters/{master_id}

    Получение одного мастера.
    """

    try:
        return await service.get_by_id(
            master_id
        )

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Master not found",
        )


@router.patch(
    "/{master_id}",
    response_model=MasterResponse,
)
async def update_master(
    master_id: int,
    data: MasterUpdate,
    service: MasterService = Depends(
        get_master_service
    ),
):
    """
    PATCH /masters/{master_id}

    Изменение мастера.
    """

    try:
        master = await service.update(
            master_id,
            data,
        )

        await service.repository.session.commit()

        return master

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Master not found",
        )


@router.delete(
    "/{master_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_master(
    master_id: int,
    service: MasterService = Depends(
        get_master_service
    ),
):
    """
    DELETE /masters/{master_id}

    Удаление мастера.
    """

    try:
        await service.delete(master_id)

        await service.repository.session.commit()

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Master not found",
        )