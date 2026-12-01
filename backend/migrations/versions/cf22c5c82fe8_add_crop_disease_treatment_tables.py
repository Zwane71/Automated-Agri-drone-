
"""add crop disease treatment tables

Revision ID: cf22c5c82fe8
Revises: 826b8ada3a1f
Create Date: 2026-12-01 14:42:02.247862
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "cf22c5c82fe8"
down_revision: Union[str, Sequence[str], None] = "826b8ada3a1f"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "crops",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("slug", sa.String(100), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.UniqueConstraint("name"),
        sa.UniqueConstraint("slug"),
    )

    op.create_table(
        "diseases",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("crop_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(150), nullable=False),
        sa.Column("slug", sa.String(150), nullable=False),
        sa.Column("simple_explanation", sa.Text(), nullable=False),
        sa.Column("symptoms", sa.Text(), nullable=True),
        sa.Column("prevention", sa.Text(), nullable=True),
        sa.Column("when_to_seek_help", sa.Text(), nullable=True),
        sa.Column("is_published", sa.Boolean(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["crop_id"], ["crops.id"], ondelete="CASCADE"
        ),
        sa.UniqueConstraint(
            "crop_id", "slug", name="uq_crop_disease_slug"
        ),
    )
    op.create_index("ix_diseases_crop_id", "diseases", ["crop_id"])

    op.create_table(
        "treatments",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("category", sa.String(50), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("instructions", sa.Text(), nullable=False),
        sa.Column("safety_notes", sa.Text(), nullable=True),
        sa.Column("application_instructions", sa.Text(), nullable=True),
        sa.Column("active_ingredient", sa.String(200), nullable=True),
        sa.Column("requires_label_confirmation", sa.Boolean(), nullable=False),
        sa.Column("is_verified", sa.Boolean(), nullable=False),
    )

    op.create_table(
        "treatment_sources",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("treatment_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("organization", sa.String(200), nullable=True),
        sa.Column("url", sa.Text(), nullable=True),
        sa.Column("country", sa.String(100), nullable=True),
        sa.Column("verification_status", sa.String(30), nullable=False),
        sa.Column("verified_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(
            ["treatment_id"], ["treatments.id"], ondelete="CASCADE"
        ),
    )
    op.create_index(
        "ix_treatment_sources_treatment_id",
        "treatment_sources",
        ["treatment_id"],
    )

    op.create_table(
        "disease_treatments",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("disease_id", sa.Integer(), nullable=False),
        sa.Column("treatment_id", sa.Integer(), nullable=False),
        sa.Column("is_primary", sa.Boolean(), nullable=False),
        sa.ForeignKeyConstraint(
            ["disease_id"], ["diseases.id"], ondelete="CASCADE"
        ),
        sa.ForeignKeyConstraint(
            ["treatment_id"], ["treatments.id"], ondelete="CASCADE"
        ),
        sa.UniqueConstraint(
            "disease_id", "treatment_id", name="uq_disease_treatment"
        ),
    )
    op.create_index(
        "ix_disease_treatments_disease_id",
        "disease_treatments",
        ["disease_id"],
    )
    op.create_index(
        "ix_disease_treatments_treatment_id",
        "disease_treatments",
        ["treatment_id"],
    )


def downgrade() -> None:
    op.drop_index(
        "ix_disease_treatments_treatment_id",
        table_name="disease_treatments",
    )
    op.drop_index(
        "ix_disease_treatments_disease_id",
        table_name="disease_treatments",
    )
    op.drop_table("disease_treatments")

    op.drop_index(
        "ix_treatment_sources_treatment_id",
        table_name="treatment_sources",
    )
    op.drop_table("treatment_sources")

    op.drop_table("treatments")

    op.drop_index("ix_diseases_crop_id", table_name="diseases")
    op.drop_table("diseases")

    op.drop_table("crops")
