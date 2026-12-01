"""Skrip seeding data awal untuk tabel ``category`` dan ``product``.

Cara pakai (dari root proyek, setelah migrasi Alembic):

    python -m pyramid_katalog.scripts.initialize_db development.ini --seed

Skrip bersifat *idempotent*: kategori dicek berdasarkan ``name`` dan produk
berdasarkan pasangan ``(name, category_id)``.
"""

import argparse
import os
import sys

from dotenv import load_dotenv
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from sqlalchemy.orm import sessionmaker

from ..models import Category, Product

SEED_CATEGORIES = [
    {
        "name": "Elektronik",
        "description": "Perangkat elektronik dan gadget.",
    },
    {
        "name": "Pakaian",
        "description": "Pakaian pria dan wanita.",
    },
    {
        "name": "Makanan",
        "description": "Makanan dan minuman kemasan.",
    },
]

SEED_PRODUCTS = [
    {
        "name": "Laptop ASUS VivoBook",
        "price": 8500000,
        "stock": 10,
        "category": "Elektronik",
    },
    {
        "name": "Smartphone Samsung Galaxy",
        "price": 4500000,
        "stock": 25,
        "category": "Elektronik",
    },
    {
        "name": "Kemeja Flanel",
        "price": 175000,
        "stock": 40,
        "category": "Pakaian",
    },
    {
        "name": "Kopi Arabika 250g",
        "price": 65000,
        "stock": 100,
        "category": "Makanan",
    },
]


def seed(session):
    """Menambahkan data awal (hanya jika belum ada).

    Returns:
        tuple: (jumlah_kategori_baru, jumlah_produk_baru)
    """
    categories = {}
    created_categories = 0
    for data in SEED_CATEGORIES:
        category = (
            session.query(Category)
            .filter(Category.name == data["name"])
            .first()
        )
        if category is None:
            category = Category(**data)
            session.add(category)
            created_categories += 1
        categories[data["name"]] = category
    session.flush()

    created_products = 0
    for data in SEED_PRODUCTS:
        category = categories[data["category"]]
        exists = (
            session.query(Product)
            .filter(
                Product.name == data["name"],
                Product.category_id == category.id,
            )
            .first()
        )
        if exists is None:
            session.add(
                Product(
                    name=data["name"],
                    price=data["price"],
                    stock=data["stock"],
                    category=category,
                )
            )
            created_products += 1

    return created_categories, created_products


def main(argv=sys.argv):
    """Entry point skrip seeding."""
    parser = argparse.ArgumentParser(description="Seeding data awal aplikasi.")
    parser.add_argument(
        "config_uri",
        help="Path file .ini, contoh: development.ini",
    )
    parser.add_argument(
        "--seed",
        action="store_true",
        help="Isi data awal ke database (idempotent).",
    )
    args = parser.parse_args(argv[1:])

    load_dotenv()
    setup_logging(args.config_uri)
    settings = get_appsettings(args.config_uri)

    database_url = os.environ.get("DATABASE_URL")
    if database_url:
        settings["sqlalchemy.url"] = database_url

    engine = engine_from_config(settings, "sqlalchemy.")
    session_factory = sessionmaker(bind=engine)
    session = session_factory()
    try:
        if args.seed:
            created_categories, created_products = seed(session)
            session.commit()
            print(
                "Seeding selesai: "
                f"{created_categories} kategori dan "
                f"{created_products} produk ditambahkan."
            )
        else:
            print(
                "Tidak ada aksi. Jalankan dengan opsi --seed "
                "untuk mengisi data awal."
            )
    finally:
        session.close()


if __name__ == "__main__":
    main()
