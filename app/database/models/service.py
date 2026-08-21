from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.models.base import Base


if TYPE_CHECKING:
    # Эти импорты используются только для подсказок типов.
    # Во время запуска приложения они не выполняются.
    from app.database.models.booking import Booking


class Service(Base):
    """
    Услуга, которую предоставляет парикмахерская.

    Например:
    - Мужская стрижка
    - Стрижка + борода
    - Детская стрижка
    """

    __tablename__ = "services"

    # Уникальный ID услуги.
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    # Название услуги.
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Описание услуги.
    description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    # Цена услуги.
    #
    # Numeric используем для денег,
    # чтобы не было проблем с float.
    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    # Продолжительность услуги в минутах.
    #
    # Например:
    # 30 минут
    # 60 минут
    # 90 минут
    duration_minutes: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    # Активна ли услуга.
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    # Обратная связь с записями.
    #
    # Один Service может присутствовать
    # во многих Booking.
    bookings: Mapped[list["Booking"]] = relationship(
        back_populates="service"
    )