from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


if TYPE_CHECKING:
    from .booking import Booking


class User(Base):
    """
    Клиент парикмахерской.

    Пользователь приходит в нашу систему через Telegram,
    поэтому telegram_id является уникальным идентификатором
    клиента внутри Telegram.
    """

    __tablename__ = "users"

    # Первичный ключ таблицы.
    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    # Telegram ID пользователя.
    #
    # BigInteger используется потому, что Telegram ID
    # может быть большим целым числом.
    telegram_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True,
        nullable=False,
    )

    # Имя клиента.
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Номер телефона.
    #
    # | None означает, что телефон может отсутствовать.
    phone: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    # Дата и время регистрации клиента.
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # Один пользователь может иметь много записей.
    #
    # Например:
    #
    # user.bookings
    #
    # вернёт список его записей.
    bookings: Mapped[list["Booking"]] = relationship(
        back_populates="user",
    )