"""Service layer untuk resource ``Category``."""

from ..models.category import Category
from .exceptions import ServiceError


class CategoryService:
    """Logika bisnis CRUD Category (tanpa bergantung pada objek HTTP)."""

    def __init__(self, dbsession):
        self.dbsession = dbsession

    def list(self):
        """Mengambil seluruh kategori (urut berdasarkan id)."""
        return self.dbsession.query(Category).order_by(Category.id).all()

    def get(self, category_id):
        """Mengambil satu kategori berdasarkan id (None bila tidak ada)."""
        return self.dbsession.get(Category, category_id)

    def create(self, data):
        """Membuat kategori baru.

        Raises:
            ServiceError: Bila nama kategori sudah dipakai.
        """
        duplicate = (
            self.dbsession.query(Category)
            .filter(Category.name == data["name"])
            .first()
        )
        if duplicate is not None:
            raise ServiceError(f"Nama kategori '{data['name']}' sudah ada")

        category = Category(
            name=data["name"],
            description=data.get("description", ""),
        )
        self.dbsession.add(category)
        self.dbsession.flush()
        return category

    def update(self, category, data):
        """Memperbarui kategori (partial update).

        Raises:
            ServiceError: Bila nama baru sudah dipakai kategori lain.
        """
        if "name" in data:
            duplicate = (
                self.dbsession.query(Category)
                .filter(
                    Category.name == data["name"],
                    Category.id != category.id,
                )
                .first()
            )
            if duplicate is not None:
                raise ServiceError(f"Nama kategori '{data['name']}' sudah ada")

        for field in ("name", "description"):
            if field in data:
                setattr(category, field, data[field])

        self.dbsession.flush()
        return category

    def delete(self, category):
        """Menghapus kategori beserta produk-produknya (cascade)."""
        self.dbsession.delete(category)
