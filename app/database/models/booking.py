from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.models.base import Base


if TYPE_CHECKING:
    from app.database.models.user import User
    from app.database.models.master import Master
    from app.database.models.service import Service


class Booking(Base):
    """
    Запись клиента в парикмахерскую.

    Одна запись связывает:

    User
        ↓
    Master
        ↓
    Service
        ↓
    Время записи
    """

    __tablename__ = "bookings"

    # Уникальный ID записи.
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    # ID клиента.
    #
    # ForeignKey означает:
    # это поле ссылается на users.id.
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    # ID мастера.
    #
    # Ссылается на masters.id.
    master_id: Mapped[int] = mapped_column(
        ForeignKey("masters.id"),
        nullable=False,
        index=True,
    )

    # ID услуги.
    #
    # Ссылается на services.id.
    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id"),
        nullable=False,
        index=True,
    )

    # Начало записи.
    #
    # Например:
    # 2026-08-25 15:00
    time_from: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        index=True,
    )

    # Конец записи.
    #
    # Например:
    # 2026-08-25 16:00
    time_to: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    # Статус записи.
    #
    # Пока сделаем обычной строкой.
    #
    # В будущем можем заменить на Enum.
    status: Mapped[str] = mapped_column(
        String(30),
        default="confirmed",
        nullable=False,
    )

    # -------------------------
    # RELATIONSHIPS
    # -------------------------

    # Клиент, который сделал запись.
    user: Mapped["User"] = relationship(
        back_populates="bookings"
    )

    # Мастер, к которому записались.
    master: Mapped["Master"] = relationship(
        back_populates="bookings"
    )

    # Услуга, которую будут оказывать.
    service: Mapped["Service"] = relationship(
        back_populates="bookings"
    )