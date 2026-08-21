from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ServiceCreate(BaseModel):
    """
    Данные для создания услуги.
    """

    name: str = Field(
        min_length=1,
        max_length=100,
    )

    description: str | None = Field(
        default=None,
        max_length=500,
    )

    price: Decimal = Field(
        gt=0,
    )

    duration_minutes: int = Field(
        gt=0,
    )


class ServiceUpdate(BaseModel):
    """
    Данные для изменения услуги.

    Все поля необязательные.
    """

    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    description: str | None = Field(
        default=None,
        max_length=500,
    )

    price: Decimal | None = Field(
        default=None,
        gt=0,
    )

    duration_minutes: int | None = Field(
        default=None,
        gt=0,
    )

    is_active: bool | None = None


class ServiceResponse(BaseModel):
    """
    Данные, которые API возвращает клиенту.
    """

    id: int
    name: str
    description: str | None
    price: Decimal
    duration_minutes: int
    is_active: bool

    model_config = ConfigDict(
        from_attributes=True,
    )