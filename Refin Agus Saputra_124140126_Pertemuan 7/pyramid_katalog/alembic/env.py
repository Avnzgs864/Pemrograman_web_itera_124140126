"""Konfigurasi lingkungan Alembic untuk aplikasi ``pyramid_katalog``.

Prioritas URL database:
1. argumen ``-x url=...`` (mis. PostgreSQL),
2. variabel lingkungan ``DATABASE_URL`` (dibaca dari file ``.env``),
3. nilai ``sqlalchemy.url`` pada ``alembic.ini`` (default SQLite).
"""

import os
from logging.config import fileConfig

from alembic import context
from dotenv import load_dotenv
from sqlalchemy import engine_from_config, pool

from pyramid_katalog.models import Base

# Muat variabel dari file .env (bila ada).
load_dotenv()

# Objek konfigurasi Alembic.
config = context.config

# Terapkan konfigurasi logging dari alembic.ini.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata target untuk autogenerate.
target_metadata = Base.metadata


def get_url():
    """Mengambil URL database sesuai urutan prioritas di atas."""
    x_args = context.get_x_argument(as_dictionary=True)
    return (
        x_args.get("url")
        or os.environ.get("DATABASE_URL")
        or config.get_main_option("sqlalchemy.url")
    )


def run_migrations_offline():
    """Menjalankan migrasi dalam mode 'offline' (menghasilkan SQL)."""
    context.configure(
        url=get_url(),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_as_batch=True,
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Menjalankan migrasi dengan koneksi database nyata."""
    section = config.get_section(config.config_ini_section) or {}
    section["sqlalchemy.url"] = get_url()

    connectable = engine_from_config(
        section,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            render_as_batch=True,
            compare_type=True,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
