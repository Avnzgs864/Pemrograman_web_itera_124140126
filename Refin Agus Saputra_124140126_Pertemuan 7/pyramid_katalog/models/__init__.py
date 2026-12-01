"""Registrasi seluruh model ORM.

Import di sini membuat ``Base.metadata`` mengenali semua tabel sehingga
Alembic ``--autogenerate`` dapat mendeteksinya.
"""

from .category import Category
from .meta import Base
from .product import Product

__all__ = ["Base", "Category", "Product"]
