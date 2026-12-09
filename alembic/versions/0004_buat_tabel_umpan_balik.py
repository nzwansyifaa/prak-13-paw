"""buat tabel umpan_balik

Revision ID: 0004_umpan_balik
Revises: 0003_kategori_item
"""

from alembic import op
import sqlalchemy as sa

revision = "0004_umpan_balik"
down_revision = "0003_kategori_item"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "umpan_balik",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("berguna", sa.Boolean(), nullable=False),
        sa.Column("konteks", sa.String(length=50), nullable=False),
        sa.Column("komentar", sa.Text(), nullable=True),
        sa.Column(
            "dibuat_pada",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_table("umpan_balik")
