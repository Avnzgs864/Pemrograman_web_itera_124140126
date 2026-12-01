"""create matakuliah table

Revision ID: 20261112_02
Revises: 20261112_01
Create Date: 2026-11-12 09:05:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "20261112_02"
down_revision = "20261112_01"
branch_labels = None
depends_on = None


def upgrade():
    """Membuat tabel ``matakuliah``."""
    op.create_table(
        "matakuliah",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("kode_mk", sa.Text(), nullable=False),
        sa.Column("nama_mk", sa.Text(), nullable=False),
        sa.Column("sks", sa.Integer(), nullable=False),
        sa.Column("semester", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_matakuliah")),
        sa.UniqueConstraint("kode_mk", name=op.f("uq_matakuliah_kode_mk")),
    )


def downgrade():
    """Menghapus tabel ``matakuliah``."""
    op.drop_table("matakuliah")
