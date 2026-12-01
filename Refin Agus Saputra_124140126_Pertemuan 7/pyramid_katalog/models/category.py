"""Model ORM untuk ``Category`` (kategori produk).

Relasi: satu Category memiliki banyak Product (one-to-many).
"""

from sqlalchemy import Column, Integer, Text
from sqlalchemy.orm import relationship

from .meta import Base


class Category(Base):
    """Tabel ``category``."""

    __tablename__ = "category"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Text, unique=True, nullable=False)
    description = Column(Text, nullable=False, default="")

    # Relationship ke Product. Menghapus kategori akan ikut menghapus
    # produk-produknya (cascade delete-orphan).
    products = relationship(
        "Product",
        back_populates="category",
        cascade="all, delete-orphan",
    )

    def to_dict(self):
        """Serialisasi objek menjadi dictionary siap-JSON."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "product_count": len(self.products),
        }

    def __repr__(self):  # pragma: no cover - bantuan debugging
        return f"<Category(id={self.id}, name={self.name!r})>"
