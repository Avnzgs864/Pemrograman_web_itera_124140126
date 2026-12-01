"""Kumpulan skema Marshmallow untuk validasi input & serialisasi output."""

from .category import CategorySchema, CategoryUpdateSchema
from .product import ProductSchema, ProductUpdateSchema

__all__ = [
    "CategorySchema",
    "CategoryUpdateSchema",
    "ProductSchema",
    "ProductUpdateSchema",
]
