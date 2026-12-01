"""Model ORM untuk ``Product`` (produk).

Relasi: setiap Product dimiliki oleh satu Category (many-to-one) melalui
foreign key ``category_id``.
"""

from sqlalchemy import Column, ForeignKey, Integer, Numeric, Text
from sqlalchemy.orm import relationship

from .meta import Base


class Product(Base):
    """Tabel ``product``."""

    __tablename__ = "product"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Text, nullable=False)
    price = Column(Numeric(12, 2), nullable=False)
    stock = Column(Integer, nullable=False, default=0)

    category_id = Column(
        Integer,
        ForeignKey("category.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Relationship balik ke Category.
    category = relationship("Category", back_populates="products")

    def to_dict(self):
        """Serialisasi objek menjadi dictionary siap-JSON."""
        return {
            "id": self.id,
            "name": self.name,
            "price": float(self.price),
            "stock": self.stock,
            "category_id": self.category_id,
            "category": (
                {"id": self.category.id, "name": self.category.name}
                if self.category is not None
                else None
            ),
        }

    def __repr__(self):  # pragma: no cover - bantuan debugging
        return f"<Product(id={self.id}, name={self.name!r})>"
