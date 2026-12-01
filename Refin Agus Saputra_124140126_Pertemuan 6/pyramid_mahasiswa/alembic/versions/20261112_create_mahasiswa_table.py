"""create mahasiswa table

Revision ID: 20261112_01
Revises:
Create Date: 2026-11-12 09:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "20261112_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    """Membuat tabel ``mahasiswa``."""
    op.create_table(
        "mahasiswa",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("nim", sa.Text(), nullable=False),
        sa.Column("nama", sa.Text(), nullable=False),
        sa.Column("jurusan", sa.Text(), nullable=False),
        sa.Column("angkatan", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_mahasiswa")),
        sa.UniqueConstraint("nim", name=op.f("uq_mahasiswa_nim")),
    )


def downgrade():
    """Menghapus tabel ``mahasiswa``."""
    op.drop_table("mahasiswa")
