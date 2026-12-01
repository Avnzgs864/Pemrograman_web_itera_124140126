"""Konfigurasi metadata SQLAlchemy yang dipakai bersama oleh semua model."""

from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.schema import MetaData

# Naming convention agar nama constraint konsisten dan autorevisi Alembic
# tidak menghasilkan nama acak.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

metadata = MetaData(naming_convention=NAMING_CONVENTION)


class Base(DeclarativeBase):
    """Base class deklaratif untuk seluruh model ORM."""

    metadata = metadata
