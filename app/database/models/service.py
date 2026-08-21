from decimal import Decimal

from sqlalchemy import Boolean, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.models.base import Base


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
    # Numeric(10, 2) позволяет хранить:
    # 1500.00
    # 2200.50
    #
    # Для денег Decimal лучше, чем float.
    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    # Продолжительность услуги в минутах.
    #
    # Например:
    # 30
    # 60
    # 90
    duration_minutes: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    # Активна ли услуга.
    #
    # Вместо удаления услуги можно сделать:
    #
    # is_active = False
    #
    # Тогда старые записи клиентов не сломаются.
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )