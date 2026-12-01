from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.database import Base


class Crop(Base):
    __tablename__ = "crops"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text)

    diseases = relationship(
        "Disease",
        back_populates="crop",
        cascade="all, delete-orphan",
    )


class Disease(Base):
    __tablename__ = "diseases"
    __table_args__ = (
        UniqueConstraint("crop_id", "slug", name="uq_crop_disease_slug"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    crop_id: Mapped[int] = mapped_column(
        ForeignKey("crops.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    name: Mapped[str] = mapped_column(String(150), nullable=False)
    slug: Mapped[str] = mapped_column(String(150), nullable=False)

    simple_explanation: Mapped[str] = mapped_column(Text, nullable=False)
    symptoms: Mapped[str | None] = mapped_column(Text)
    prevention: Mapped[str | None] = mapped_column(Text)
    when_to_seek_help: Mapped[str | None] = mapped_column(Text)

    is_published: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    crop = relationship("Crop", back_populates="diseases")

    disease_treatments = relationship(
        "DiseaseTreatment",
        back_populates="disease",
        cascade="all, delete-orphan",
    )


class Treatment(Base):
    __tablename__ = "treatments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    name: Mapped[str] = mapped_column(String(200), nullable=False)
    category: Mapped[str] = mapped_column(
        String(50), nullable=False
    )
    description: Mapped[str] = mapped_column(Text, nullable=False)
    instructions: Mapped[str] = mapped_column(Text, nullable=False)
    safety_notes: Mapped[str | None] = mapped_column(Text)

    application_instructions: Mapped[str | None] = mapped_column(Text)
    active_ingredient: Mapped[str | None] = mapped_column(String(200))

    requires_label_confirmation: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    is_verified: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )

    disease_treatments = relationship(
        "DiseaseTreatment",
        back_populates="treatment",
        cascade="all, delete-orphan",
    )

    sources = relationship(
        "TreatmentSource",
        back_populates="treatment",
        cascade="all, delete-orphan",
    )


class DiseaseTreatment(Base):
    __tablename__ = "disease_treatments"
    __table_args__ = (
        UniqueConstraint(
            "disease_id",
            "treatment_id",
            name="uq_disease_treatment",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    disease_id: Mapped[int] = mapped_column(
        ForeignKey("diseases.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    treatment_id: Mapped[int] = mapped_column(
        ForeignKey("treatments.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    is_primary: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )

    disease = relationship(
        "Disease",
        back_populates="disease_treatments",
    )

    treatment = relationship(
        "Treatment",
        back_populates="disease_treatments",
    )


class TreatmentSource(Base):
    __tablename__ = "treatment_sources"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    treatment_id: Mapped[int] = mapped_column(
        ForeignKey("treatments.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    organization: Mapped[str | None] = mapped_column(String(200))
    url: Mapped[str | None] = mapped_column(Text)
    country: Mapped[str | None] = mapped_column(String(100))

    verification_status: Mapped[str] = mapped_column(
        String(30), default="PENDING", nullable=False
    )

    verified_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )

    treatment = relationship("Treatment", back_populates="sources")