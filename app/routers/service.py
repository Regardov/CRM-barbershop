from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.database import get_session
from app.repositories.service import ServiceRepository
from app.schemas.service import (
    ServiceCreate,
    ServiceResponse,
    ServiceUpdate,
)
from app.services.service import ServiceService


router = APIRouter(
    prefix="/services",
    tags=["Services"],
)


def get_service_service(
    session: AsyncSession = Depends(get_session),
) -> ServiceService:
    """
    Создаём ServiceService через Dependency Injection.
    """

    repository = ServiceRepository(
        session
    )

    return ServiceService(
        repository
    )


@router.post(
    "/",
    response_model=ServiceResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_service(
    data: ServiceCreate,
    service: ServiceService = Depends(
        get_service_service
    ),
):
    """
    POST /services/

    Создание услуги.
    """

    result = await service.create(data)

    await service.repository.session.commit()

    return result


@router.get(
    "/",
    response_model=list[ServiceResponse],
)
async def get_services(
    service: ServiceService = Depends(
        get_service_service
    ),
):
    """
    GET /services/

    Получение всех услуг.
    """

    return await service.get_all()


@router.get(
    "/{service_id}",
    response_model=ServiceResponse,
)
async def get_service(
    service_id: int,
    service: ServiceService = Depends(
        get_service_service
    ),
):
    """
    GET /services/{service_id}

    Получение одной услуги.
    """

    try:
        return await service.get_by_id(
            service_id
        )

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Service not found",
        )


@router.patch(
    "/{service_id}",
    response_model=ServiceResponse,
)
async def update_service(
    service_id: int,
    data: ServiceUpdate,
    service: ServiceService = Depends(
        get_service_service
    ),
):
    """
    PATCH /services/{service_id}

    Изменение услуги.
    """

    try:
        result = await service.update(
            service_id,
            data,
        )

        await service.repository.session.commit()

        return result

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Service not found",
        )


@router.delete(
    "/{service_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_service(
    service_id: int,
    service: ServiceService = Depends(
        get_service_service
    ),
):
    """
    DELETE /services/{service_id}

    Удаление услуги.
    """

    try:
        await service.delete(service_id)

        await service.repository.session.commit()

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Service not found",
        )