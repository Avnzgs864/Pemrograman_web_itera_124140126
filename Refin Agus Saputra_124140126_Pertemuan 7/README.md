# Pertemuan 7 — REST API Katalog Produk (Category & Product)

## Identitas Praktikan

| Keterangan | Isi |
|---|---|
| Nama | **Refin Agus Saputra** |
| NIM | **124140126** |
| Kelas | **RA** |
| Mata Kuliah | Pemrograman Web |
| Repository | <https://github.com/Avnzgs864/Pemrograman_web_itera_124140126> |

## Deskripsi Aplikasi

Aplikasi backend **RESTful API** berbasis **Pyramid** untuk domain katalog
produk. Terdapat **dua model yang berelasi**:

```
Category (1) ────< Product (N)
```

- **Category** — kategori produk. Kolom: `id`, `name` (unik), `description`.
  Memiliki `relationship` ke banyak `Product`.
- **Product** — produk. Kolom: `id`, `name`, `price`, `stock`,
  `category_id` (foreign key ke `category.id`). Memiliki `relationship`
  balik ke `Category`.

Relasi **one-to-many** diimplementasikan dengan `ForeignKey` +
`relationship(back_populates=...)` pada SQLAlchemy. Menghapus kategori akan
ikut menghapus produk-produknya (`cascade="all, delete-orphan"` dan
`ondelete="CASCADE"`).

## Fitur

- CRUD lengkap untuk `Category` dan `Product` (Create, Read All, Read Detail,
  Update, Delete).
- Validasi **input** dan **output** menggunakan **Marshmallow**
  (`schemas/`).
- **Service layer** (`services/`) memisahkan logika bisnis dari views.
- **Migrasi database** dengan **Alembic** (dua revisi: tabel `category`,
  lalu tabel `product`).
- **Unit test** dengan **pytest** + WebTest (seluruh endpoint CRUD).
- Konfigurasi database melalui file **`.env`** (`DATABASE_URL`).
- Seeding data contoh (3 kategori, 4 produk).

## Struktur Proyek

```
Refin Agus Saputra_124140126_Pertemuan 7/
├── alembic.ini
├── development.ini
├── production.ini
├── setup.py
├── pytest.ini
├── .env.example
├── .gitignore
├── README.md
├── pyramid_katalog/
│   ├── __init__.py          # app factory + request.dbsession
│   ├── routes.py            # route + predicate request_method
│   ├── models/              # SQLAlchemy: Category, Product
│   ├── schemas/             # Marshmallow: validasi & serialisasi
│   ├── services/            # service layer (logika bisnis)
│   ├── views/               # controller tipis (HTTP)
│   ├── scripts/             # initialize_db.py (seeding)
│   └── alembic/             # env.py + versions/
├── tests/                   # pytest (Category & Product)
└── screenshot/              # bukti migrasi, seeding, pytest, API
```

## Prasyarat

- Python 3.10+ (diuji dengan Python 3.13)
- pip
- (Opsional) PostgreSQL bila ingin memakai database produksi

## Instalasi

```bash
# 1. Masuk ke folder proyek
cd "Refin Agus Saputra_124140126_Pertemuan 7"

# 2. Buat & aktifkan virtual environment
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# Windows (CMD)
venv\Scripts\activate.bat
# Linux/macOS
source venv/bin/activate

# 3. Install aplikasi + dependency pengujian
pip install --upgrade pip
pip install -e ".[testing]"
```

## Konfigurasi `.env`

Salin contoh konfigurasi, lalu sesuaikan bila perlu:

```bash
copy .env.example .env        # Windows
cp .env.example .env          # Linux/macOS
```

Isi `.env` (default SQLite untuk pengembangan):

```dotenv
DATABASE_URL=sqlite:///pyramid_katalog.sqlite
```

Untuk PostgreSQL:

```dotenv
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/pyramid_katalog
```

> File `.env` **tidak diunggah** ke GitHub (sudah masuk `.gitignore`).
> Nilai `DATABASE_URL` pada `.env` diprioritaskan di atas `sqlalchemy.url`
> pada file `.ini` (lihat `pyramid_katalog/__init__.py` dan
> `pyramid_katalog/alembic/env.py`).

## Migrasi Database (Alembic)

Jalankan dari root proyek (pastikan venv aktif):

```bash
# Terapkan seluruh migrasi
alembic upgrade head

# Cek revisi yang sedang aktif
alembic current

# Melihat riwayat revisi
alembic history

# Rollback seluruh migrasi (opsional)
alembic downgrade base
```

Alembic membaca `DATABASE_URL` dari `.env`. Untuk database lain tanpa
mengubah `.env`, gunakan argumen `-x`:

```bash
alembic -x url=postgresql+psycopg2://postgres:postgres@localhost:5432/pyramid_katalog upgrade head
```

### Seeding data contoh (opsional)

```bash
python -m pyramid_katalog.scripts.initialize_db development.ini --seed
```

Skrip bersifat idempotent (tidak menggandakan data bila dijalankan ulang).

## Menjalankan Server

```bash
pserve development.ini
```

Server berjalan di <http://localhost:6543>. Halaman root `/` menampilkan
identitas praktikan dan daftar endpoint.

Untuk mode produksi:

```bash
pserve production.ini
```

## Menjalankan Unit Test

```bash
pytest
```

atau lebih ringkas:

```bash
pytest -q
```

Test menggunakan database SQLite sementara (file terpisah per-test) sehingga
tidak menyentuh database pengembangan. Cakupan test mencakup:

- `POST`, `GET` (list & detail), `PUT`, `DELETE` untuk **Category**
- `POST`, `GET` (list, filter, detail), `PUT`, `DELETE` untuk **Product**
- Validasi input (field wajib, nilai tidak valid) → HTTP 400
- Data tidak ditemukan → HTTP 404
- Validasi relasi (`category_id` tidak ada) → HTTP 400

## Dokumentasi API

Base URL: `http://localhost:6543`

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/api/categories` | Daftar semua kategori |
| POST | `/api/categories` | Buat kategori |
| GET | `/api/categories/{id}` | Detail kategori |
| PUT | `/api/categories/{id}` | Ubah kategori (partial) |
| DELETE | `/api/categories/{id}` | Hapus kategori |
| GET | `/api/products` | Daftar produk (opsional `?category_id=`) |
| POST | `/api/products` | Buat produk |
| GET | `/api/products/{id}` | Detail produk |
| PUT | `/api/products/{id}` | Ubah produk (partial) |
| DELETE | `/api/products/{id}` | Hapus produk |

### Status Code

| Kode | Arti |
|---|---|
| `200` | Berhasil (GET/PUT/DELETE) |
| `201` | Berhasil membuat data baru (POST) |
| `400` | Validasi gagal / aturan bisnis dilanggar |
| `404` | Data tidak ditemukan |

### Contoh `curl`

**1. Membuat kategori**

```bash
curl -i -X POST http://localhost:6543/api/categories \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Elektronik\",\"description\":\"Perangkat elektronik\"}"
```

**2. Daftar kategori**

```bash
curl http://localhost:6543/api/categories
```

**3. Detail kategori**

```bash
curl http://localhost:6543/api/categories/1
```

**4. Mengubah kategori**

```bash
curl -i -X PUT http://localhost:6543/api/categories/1 \
  -H "Content-Type: application/json" \
  -d "{\"description\":\"Gadget dan elektronik\"}"
```

**5. Membuat produk (relasi ke kategori)**

```bash
curl -i -X POST http://localhost:6543/api/products \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Laptop ASUS\",\"price\":8500000,\"stock\":10,\"category_id\":1}"
```

**6. Daftar produk + filter kategori**

```bash
curl "http://localhost:6543/api/products?category_id=1"
```

**7. Detail produk**

```bash
curl http://localhost:6543/api/products/1
```

**8. Mengubah produk**

```bash
curl -i -X PUT http://localhost:6543/api/products/1 \
  -H "Content-Type: application/json" \
  -d "{\"price\":7999000,\"stock\":8}"
```

**9. Menghapus produk**

```bash
curl -i -X DELETE http://localhost:6543/api/products/1
```

**10. Menghapus kategori**

```bash
curl -i -X DELETE http://localhost:6543/api/categories/1
```

### Contoh Response

`POST /api/products` → `201 Created`

```json
{
  "status": "success",
  "message": "Produk berhasil dibuat",
  "data": {
    "id": 1,
    "name": "Laptop ASUS",
    "price": 8500000.0,
    "stock": 10,
    "category_id": 1,
    "category": {
      "id": 1,
      "name": "Elektronik",
      "description": "Perangkat elektronik",
      "product_count": 1
    }
  }
}
```

`POST /api/products` tanpa `price` → `400 Bad Request`

```json
{
  "status": "error",
  "message": "Validasi gagal",
  "errors": {
    "price": ["price wajib diisi"]
  }
}
```

`GET /api/categories/999` → `404 Not Found`

```json
{
  "status": "error",
  "message": "Kategori tidak ditemukan"
}
```

## Frontend React (Bonus)

Bagian **bonus frontend React tidak dikerjakan** pada tugas ini. Fokus
pengerjaan adalah backend REST API sesuai rubrik wajib. Bila ingin
menambahkan React di kemudian hari:

```bash
# di folder frontend/ (terpisah dari proyek Python)
npm install
npm run dev
```

Pastikan backend berjalan di `http://localhost:6543` dan atur proxy/CORS
sesuai kebutuhan. Folder `node_modules/` dan `dist/` sudah tercantum pada
`.gitignore`.

## Screenshot Bukti

### 1. Migrasi Database dengan Alembic

Menampilkan proses `alembic downgrade base`, `alembic upgrade head`,
`alembic current`, dan `alembic history`.

![Migrasi database Alembic](screenshot/01_migrasi.png)

### 2. Seeding Data Awal

Menampilkan hasil seeding 3 kategori dan 4 produk, beserta isi tabel
`category` dan `product`.

![Seeding data awal](screenshot/02_seeding.png)

### 3. Unit Test dengan pytest

Menampilkan seluruh 14 test CRUD Category & Product yang lulus.

![Hasil pytest](screenshot/03_pytest.png)

### 4. Pengujian Endpoint REST API

Menampilkan pengujian endpoint nyata dengan `curl`: Create, Read, Update,
Delete, validasi (400), dan data tidak ditemukan (404).

![Pengujian endpoint REST API](screenshot/04_api_curl.png)

## Berkas yang Tidak Diunggah

Sesuai ketentuan, berkas berikut tidak diunggah ke GitHub dan sudah
didaftarkan pada `.gitignore`:

- `venv/`
- `.env`
- `__pycache__/` dan `*.pyc`
- `node_modules/`
- `*.sqlite` (database lokal)

## Lisensi

Proyek ini dibuat untuk keperluan tugas mata kuliah Pemrograman Web,
Program Studi Teknik Informatika, Universitas Lampung.