from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


if TYPE_CHECKING:
    from .master import Master
    from .service import Service
    from .user import User


class BookingStatus(str, Enum):
    """
    Возможные состояния записи клиента.
    """

    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Booking(Base):
    """
    Запись клиента к определённому мастеру
    на определённую услугу.
    """

    __tablename__ = "bookings"

    # Первичный ключ.
    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    # ID клиента.
    #
    # Ссылается на users.id.
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    # ID мастера.
    #
    # Ссылается на masters.id.
    master_id: Mapped[int] = mapped_column(
        ForeignKey("masters.id"),
        nullable=False,
    )

    # ID услуги.
    #
    # Ссылается на services.id.
    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id"),
        nullable=False,
    )

    # Начало записи.
    #
    # Например:
    # 2026-08-25 15:00
    start_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    # Конец записи.
    #
    # Например:
    # 2026-08-25 16:00
    end_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    # Статус записи.
    status: Mapped[BookingStatus] = mapped_column(
        String(20),
        default=BookingStatus.PENDING,
        nullable=False,
    )

    # Когда запись была создана.
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # Связь с клиентом.
    #
    # booking.user
    user: Mapped["User"] = relationship(
        back_populates="bookings",
    )

    # Связь с мастером.
    #
    # booking.master
    master: Mapped["Master"] = relationship(
        back_populates="bookings",
    )

    # Связь с услугой.
    #
    # booking.service
    service: Mapped["Service"] = relationship(
        back_populates="bookings",
    )