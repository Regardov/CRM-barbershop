from datetime import time
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Integer, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


if TYPE_CHECKING:
    from .master import Master


class WorkSchedule(Base):
    """
    Рабочее расписание мастера.

    weekday:
        1 = понедельник
        2 = вторник
        ...
        7 = воскресенье
    """

    __tablename__ = "work_schedules"

    # Первичный ключ.
    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    # ID мастера.
    #
    # Ссылается на masters.id.
    master_id: Mapped[int] = mapped_column(
        ForeignKey("masters.id"),
        nullable=False,
    )

    # День недели.
    weekday: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    # Время начала работы.
    start_time: Mapped[time] = mapped_column(
        Time,
        nullable=False,
    )

    # Время окончания работы.
    end_time: Mapped[time] = mapped_column(
        Time,
        nullable=False,
    )

    # Связь с мастером.
    #
    # schedule.master
    master: Mapped["Master"] = relationship(
        back_populates="schedules",
    )