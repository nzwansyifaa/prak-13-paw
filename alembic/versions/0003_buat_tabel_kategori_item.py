"""buat tabel kategori dan item

Revision ID: 0003_kategori_item
Revises: 0002_deskripsi
Create Date: 2026-12-09
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0003_kategori_item"
down_revision: Union[str, Sequence[str], None] = "0002_deskripsi"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "kategori",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("nama", sa.String(length=50), nullable=False),
        sa.CheckConstraint("length(nama) >= 3", name="ck_kategori_nama"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("nama"),
    )
    op.create_table(
        "item",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("judul", sa.String(length=150), nullable=False),
        sa.Column("kategori_id", sa.Integer(), nullable=False),
        sa.Column("teknologi", sa.String(length=100), nullable=False),
        sa.Column("tahun", sa.Integer(), nullable=False),
        sa.Column("tautan", sa.Text(), nullable=False),
        sa.CheckConstraint("length(judul) >= 3", name="ck_item_judul"),
        sa.CheckConstraint("tahun BETWEEN 1900 AND 2100", name="ck_item_tahun"),
        sa.ForeignKeyConstraint(["kategori_id"], ["kategori.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    op.drop_table("item")
    op.drop_table("kategori")
