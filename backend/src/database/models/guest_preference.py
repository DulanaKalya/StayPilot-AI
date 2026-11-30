from datetime import datetime
from uuid import UUID

from sqlalchemy import (
    String,
    Uuid,
    ForeignKey,
    DateTime,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from src.database.models import Base


class GuestPreference(Base):

    __tablename__ = "guest_preferences"

    guest_id: Mapped[UUID] = mapped_column(
        Uuid,
        ForeignKey(
            "guests.id",
            ondelete="CASCADE"
        ),
        primary_key=True
    )

    key: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    value: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
