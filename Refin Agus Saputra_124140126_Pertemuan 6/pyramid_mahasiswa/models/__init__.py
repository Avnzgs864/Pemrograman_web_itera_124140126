"""Registrasi seluruh model ORM.

Import model di sini membuat SQLAlchemy ``Base.metadata`` mengenali semua
tabel, sehingga Alembic ``--autogenerate`` dapat mendeteksinya.
"""

from .mahasiswa import Mahasiswa
from .matakuliah import Matakuliah
from .meta import Base

__all__ = ["Base", "Mahasiswa", "Matakuliah"]
