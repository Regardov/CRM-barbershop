from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


if TYPE_CHECKING:
    from .booking import Booking
    from .work_schedule import WorkSchedule


class Master(Base):
    """
    Мастер парикмахерской.

    Например:
        Алексей
        Максим
        Анна
    """

    __tablename__ = "masters"

    # Первичный ключ.
    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    # Имя мастера.
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Описание мастера.
    #
    # Например:
    # "Мужские стрижки, борода, 5 лет опыта"
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Активен ли мастер.
    #
    # False позволит скрыть мастера из новых записей,
    # не удаляя его из БД и не ломая старые записи.
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    # Когда мастер был добавлен.
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # Все записи этого мастера.
    bookings: Mapped[list["Booking"]] = relationship(
        back_populates="master",
    )

    # Рабочее расписание мастера.
    schedules: Mapped[list["WorkSchedule"]] = relationship(
        back_populates="master",
    )