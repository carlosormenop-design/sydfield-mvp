import uuid
from sqlalchemy import String, Integer, DateTime, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from .db import Base

class Analysis(Base):
    __tablename__ = "analyses"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
    filename: Mapped[str | None] = mapped_column(String(255), nullable=True)
    language: Mapped[str] = mapped_column(String(8), nullable=False, default="es")
    module: Mapped[str] = mapped_column(String(64), nullable=False, default="syd_field")

    overall_score: Mapped[int] = mapped_column(Integer, nullable=False)
    result_json: Mapped[str] = mapped_column(Text, nullable=False)

    consent_store_excerpt: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    script_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    script_excerpt: Mapped[str | None] = mapped_column(Text, nullable=True)
