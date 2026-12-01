"""Service layer untuk resource ``Product``."""

from ..models.category import Category
from ..models.product import Product
from .exceptions import ServiceError


class ProductService:
    """Logika bisnis CRUD Product (tanpa bergantung pada objek HTTP)."""

    def __init__(self, dbsession):
        self.dbsession = dbsession

    def list(self, category_id=None):
        """Mengambil seluruh produk, opsional difilter berdasarkan kategori."""
        query = self.dbsession.query(Product)
        if category_id is not None:
            query = query.filter(Product.category_id == category_id)
        return query.order_by(Product.id).all()

    def get(self, product_id):
        """Mengambil satu produk berdasarkan id (None bila tidak ada)."""
        return self.dbsession.get(Product, product_id)

    def _get_category(self, category_id):
        """Mengambil kategori, atau melempar error bila tidak ada."""
        category = self.dbsession.get(Category, category_id)
        if category is None:
            raise ServiceError(
                f"Category dengan id {category_id} tidak ditemukan"
            )
        return category

    def create(self, data):
        """Membuat produk baru dan menghubungkannya ke kategori.

        Raises:
            ServiceError: Bila ``category_id`` tidak ditemukan.
        """
        category = self._get_category(data["category_id"])
        product = Product(
            name=data["name"],
            price=data["price"],
            stock=data["stock"],
            category=category,
        )
        self.dbsession.add(product)
        self.dbsession.flush()
        return product

    def update(self, product, data):
        """Memperbarui produk (partial update).

        Raises:
            ServiceError: Bila ``category_id`` baru tidak ditemukan.
        """
        if "category_id" in data:
            product.category = self._get_category(data["category_id"])

        for field in ("name", "price", "stock"):
            if field in data:
                setattr(product, field, data[field])

        self.dbsession.flush()
        return product

    def delete(self, product):
        """Menghapus produk."""
        self.dbsession.delete(product)
