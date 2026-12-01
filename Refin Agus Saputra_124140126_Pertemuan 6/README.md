# Aplikasi RESTful API Manajemen Matakuliah (Pyramid)

Tugas Praktikum Pertemuan 6 — pengembangan aplikasi web **Pyramid** dengan
modul baru **Manajemen Data Matakuliah** berbasis database, menerapkan
model data ORM, migrasi Alembic, URL Dispatch, dan view controller CRUD.

## Identitas Mahasiswa

| Keterangan | Isi |
| --- | --- |
| Nama Lengkap | **Refin Agus Saputra** |
| NIM | **124140126** |
| Kelas Praktikum | **RA** |

## Deskripsi Singkat

Aplikasi ini menyediakan **RESTful API** untuk mengelola dua resource:

1. **Mahasiswa** (modul acuan) — `nim`, `nama`, `jurusan`, `angkatan`.
2. **Matakuliah** (modul baru) — `kode_mk`, `nama_mk`, `sks`, `semester`.

Arsitektur yang dipakai:

- **Model ORM** dengan SQLAlchemy (`DeclarativeBase`) pada
  `pyramid_mahasiswa/models/`.
- **Migrasi database** dengan Alembic pada `pyramid_mahasiswa/alembic/`.
- **URL Dispatch** pada `pyramid_mahasiswa/routes.py`, dengan predikat
  `request_method` (GET/POST/PUT/DELETE) untuk setiap operasi CRUD.
- **View controller CRUD** pada `pyramid_mahasiswa/views/` yang mengembalikan
  JSON dengan status code yang tepat (200, 400, 404).

Database default untuk pengembangan/pengujian adalah **SQLite** (tanpa server
tambahan). Konfigurasi **PostgreSQL** sudah disiapkan pada `production.ini`.

## Daftar Endpoint

| Method | URL | Keterangan | Status |
| --- | --- | --- | --- |
| GET | `/api/matakuliah` | Seluruh daftar mata kuliah | 200 |
| GET | `/api/matakuliah/{id}` | Detail mata kuliah | 200 / 404 |
| POST | `/api/matakuliah` | Tambah mata kuliah | 200 / 400 |
| PUT | `/api/matakuliah/{id}` | Perbarui mata kuliah | 200 / 400 / 404 |
| DELETE | `/api/matakuliah/{id}` | Hapus mata kuliah | 200 / 404 |
| GET | `/api/mahasiswa` | Seluruh daftar mahasiswa | 200 |
| GET | `/api/mahasiswa/{id}` | Detail mahasiswa | 200 / 404 |
| POST | `/api/mahasiswa` | Tambah mahasiswa | 200 / 400 |
| PUT | `/api/mahasiswa/{id}` | Perbarui mahasiswa | 200 / 400 / 404 |
| DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa | 200 / 404 |

Aturan validasi:

- Field wajib Matakuliah: `kode_mk`, `nama_mk`, `sks`, `semester` (400 bila
  ada yang kosong).
- `sks` dan `semester` wajib bilangan bulat **> 0** (400 bila negatif/nol).
- `kode_mk` unik (400 bila duplikat).
- ID yang tidak ditemukan mengembalikan **404**.

## Struktur Direktori

```
Refin Agus Saputra_124140126_Pertemuan 6/
├── development.ini
├── production.ini
├── alembic.ini
├── setup.py
├── README.md
├── .gitignore
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   ├── script.py.mako
    │   └── versions/
    │       ├── 20261112_create_mahasiswa_table.py
    │       └── 20261112_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py
    │   ├── meta.py
    │   ├── mahasiswa.py
    │   └── matakuliah.py
    ├── scripts/
    │   ├── __init__.py
    │   └── initialize_db.py
    └── views/
        ├── __init__.py
        ├── default.py
        ├── mahasiswa.py
        └── matakuliah.py
```

## Prasyarat

- Python 3.9+ (diuji pada Python 3.13).
- (Opsional) PostgreSQL bila ingin memakai `production.ini`.

## Langkah Instalasi

```bash
# 1. Buat virtual environment
python -m venv venv

# 2. Aktifkan virtual environment
# Windows (PowerShell):
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# 3. Install aplikasi beserta dependency
pip install -e .
```

## Migrasi Database

```bash
# Terapkan seluruh migrasi (membuat tabel mahasiswa & matakuliah)
alembic upgrade head
```

Contoh membuat revisi baru (autogenerate):

```bash
alembic revision --autogenerate -m "create matakuliah table"
```

## Seeding Data Awal

```bash
python -m pyramid_mahasiswa.scripts.initialize_db development.ini --seed
```

Perintah di atas menambahkan minimal 3 data mata kuliah awal (IF2110, IF3140,
IF2220, IF3130) beserta contoh data mahasiswa. Skrip bersifat *idempotent*
(tidak menggandakan data yang sudah ada).

## Menjalankan Server

```bash
pserve development.ini --reload
```

Server berjalan di **http://localhost:6543**. Cek halaman utama:

```bash
curl http://localhost:6543/
```

## Menggunakan PostgreSQL

1. Sesuaikan `sqlalchemy.url` pada `production.ini`, contoh:

   ```ini
   sqlalchemy.url = postgresql+psycopg2://postgres:postgres@localhost:5432/pyramid_mahasiswa
   ```

2. Terapkan migrasi ke PostgreSQL:

   ```bash
   alembic -x url=postgresql+psycopg2://postgres:postgres@localhost:5432/pyramid_mahasiswa upgrade head
   ```

3. Jalankan server produksi:

   ```bash
   pserve production.ini
   ```

## Contoh Pengujian cURL

```bash
# GET daftar matakuliah
curl -i http://localhost:6543/api/matakuliah

# GET detail matakuliah
curl -i http://localhost:6543/api/matakuliah/1

# POST tambah matakuliah
curl -i -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF3150","nama_mk":"Kecerdasan Buatan","sks":3,"semester":5}'

# PUT perbarui matakuliah
curl -i -X PUT http://localhost:6543/api/matakuliah/5 \
  -H "Content-Type: application/json" \
  -d '{"sks":4,"semester":6}'

# DELETE hapus matakuliah
curl -i -X DELETE http://localhost:6543/api/matakuliah/5
```

## Screenshot Pengujian

### 1. Migrasi & Seeding

![Migrasi dan seeding](screenshot/00_migrasi_seeding.png)

### 2. Endpoint Matakuliah (CRUD)

![Pengujian endpoint matakuliah](screenshot/01_matakuliah_endpoints.png)

### 3. Endpoint Mahasiswa (CRUD)

![Pengujian endpoint mahasiswa](screenshot/02_mahasiswa_endpoints.png)

### 4. Validasi Status Code (400 & 404)

![Validasi status code](screenshot/03_validasi_status_code.png)

## Catatan

- Direktori `venv/`, file database `*.sqlite`, cache `__pycache__/`, dan
  `*.pyc` **tidak diunggah** ke GitHub (sudah terdaftar di `.gitignore`).
- Kode ditulis mengikuti konvensi **PEP 8**.