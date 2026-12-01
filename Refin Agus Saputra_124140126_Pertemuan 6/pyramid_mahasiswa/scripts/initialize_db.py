"""Skrip seeding data awal untuk tabel ``mahasiswa`` dan ``matakuliah``.

Cara pakai (dari root proyek):

    python -m pyramid_mahasiswa.scripts.initialize_db development.ini --seed

Skrip bersifat *idempotent*: data yang sudah ada (berdasarkan ``nim`` atau
``kode_mk``) tidak akan ditambahkan dua kali.
"""

import argparse
import sys

from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from sqlalchemy.orm import sessionmaker

from ..models import Mahasiswa, Matakuliah

# Minimal 3 data mata kuliah awal.
SEED_MATAKULIAH = [
    {"kode_mk": "IF2110", "nama_mk": "Pemrograman Web", "sks": 3, "semester": 3},
    {"kode_mk": "IF3140", "nama_mk": "Basis Data", "sks": 4, "semester": 4},
    {"kode_mk": "IF2220", "nama_mk": "Struktur Data", "sks": 3, "semester": 3},
    {"kode_mk": "IF3130", "nama_mk": "Jaringan Komputer", "sks": 3, "semester": 5},
]

SEED_MAHASISWA = [
    {
        "nim": "124140126",
        "nama": "Refin Agus Saputra",
        "jurusan": "Teknik Informatika",
        "angkatan": 2024,
    },
    {
        "nim": "124140127",
        "nama": "Budi Santoso",
        "jurusan": "Sistem Informasi",
        "angkatan": 2024,
    },
]


def seed(session):
    """Menambahkan data awal (hanya jika belum ada).

    Returns:
        tuple: (jumlah_matakuliah_baru, jumlah_mahasiswa_baru)
    """
    created_mk = 0
    for data in SEED_MATAKULIAH:
        exists = (
            session.query(Matakuliah)
            .filter(Matakuliah.kode_mk == data["kode_mk"])
            .first()
        )
        if exists is None:
            session.add(Matakuliah(**data))
            created_mk += 1

    created_mhs = 0
    for data in SEED_MAHASISWA:
        exists = (
            session.query(Mahasiswa)
            .filter(Mahasiswa.nim == data["nim"])
            .first()
        )
        if exists is None:
            session.add(Mahasiswa(**data))
            created_mhs += 1

    return created_mk, created_mhs


def main(argv=sys.argv):
    """Entry point skrip seeding."""
    parser = argparse.ArgumentParser(description="Seeding data awal aplikasi.")
    parser.add_argument("config_uri", help="Path file .ini, contoh: development.ini")
    parser.add_argument(
        "--seed",
        action="store_true",
        help="Isi data awal ke database (idempotent).",
    )
    args = parser.parse_args(argv[1:])

    setup_logging(args.config_uri)
    settings = get_appsettings(args.config_uri)

    engine = engine_from_config(settings, "sqlalchemy.")
    session_factory = sessionmaker(bind=engine)
    session = session_factory()
    try:
        if args.seed:
            created_mk, created_mhs = seed(session)
            session.commit()
            print(
                "Seeding selesai: "
                f"{created_mk} matakuliah dan {created_mhs} mahasiswa ditambahkan."
            )
        else:
            print("Tidak ada aksi. Jalankan dengan opsi --seed untuk mengisi data awal.")
    finally:
        session.close()


if __name__ == "__main__":
    main()
