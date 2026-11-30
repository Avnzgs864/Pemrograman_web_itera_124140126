# Sistem Manajemen Perpustakaan Sederhana

Tugas Praktikum **Pemrograman Web / OOP Python** — Penerapan 4 Pilar OOP
(Class, Inheritance, Encapsulation, Polymorphism).

## Identitas Mahasiswa

| Keterangan | Isi |
| --- | --- |
| Nama Lengkap | **Refin Agus Saputra** |
| NIM | **124140126** |
| Kelas Praktikum | **RA** |

## Deskripsi Program

Program ini adalah simulasi **sistem manajemen perpustakaan sederhana**
berbasis terminal. Pengguna dapat menambahkan item (buku & majalah),
menampilkan katalog, mencari item, serta meminjam/mengembalikan item
sehingga status ketersediaannya ikut berubah.

Program dibagi menjadi beberapa modul agar rapi:

| File | Isi |
| --- | --- |
| `tugas_perpustakaan/library_item.py` | Abstract class `LibraryItem` + subclass `Book` & `Magazine` |
| `tugas_perpustakaan/member.py` | Class `Member` (anggota perpustakaan) |
| `tugas_perpustakaan/library.py` | Class `Library` (pengelola koleksi) |
| `tugas_perpustakaan/main.py` | Skrip demo/eksekusi seluruh fitur |

### Bagaimana 4 Pilar OOP Diterapkan

1. **Class & Object**
   Setiap entitas dibuat sebagai class (`LibraryItem`, `Book`, `Magazine`,
   `Library`, `Member`), lalu diinstansiasi menjadi objek di `main.py`.

2. **Inheritance (Pewarisan)**
   `Book` dan `Magazine` mewarisi class abstrak `LibraryItem`
   (`class Book(LibraryItem)`), sehingga otomatis memiliki atribut dasar
   seperti `_id`, `_judul`, dan `_tahun`.

3. **Encapsulation (Pembungkusan)**
   Data penting dilindungi:
   - `_id`, `_judul` → **protected** (konvensi `_`).
   - `__dipinjam` (di `LibraryItem`) dan `__koleksi` (di `Library`) →
     **private** (name mangling), hanya bisa diakses lewat method/property.
   - Status peminjaman diakses lewat `@property is_dipinjam` beserta setter
     yang memvalidasi input.

4. **Polymorphism (Polimorfisme)**
   Method `get_detail()` dan `hitung_denda()` di-*override* oleh `Book` dan
   `Magazine` dengan perilaku berbeda. Saat dipanggil dari list bertipe
   `LibraryItem`, hasilnya menyesuaikan tipe objek:
   - Buku: denda **Rp1.000/hari**.
   - Majalah: denda **Rp500/hari** dengan masa tenggang gratis 2 hari.

### Fitur Utama

- ➕ Menambahkan item ke perpustakaan (dengan pencegahan ID duplikat).
- 📚 Menampilkan katalog (semua item / hanya yang tersedia).
- 🔍 Mencari item berdasarkan **judul** atau **ID** (tidak case-sensitive).
- 🔁 Meminjam & mengembalikan item → status ketersediaan berubah.
- 💰 Perhitungan denda yang berbeda per jenis item (polymorphism).

## Panduan Menjalankan Program

Prasyarat: **Python 3.8+** (tidak butuh library tambahan; hanya modul
standar `abc`).

1. Masuk ke folder tugas:
   ```bash
   cd tugas_perpustakaan
   ```

2. Jalankan program:
   ```bash
   python main.py
   ```

3. (Opsional) Menjalankan file latihan OOP:
   ```bash
   cd ../latihan
   python 01_everything_is_object.py
   ```

## Screenshot Output

Bukti eksekusi `python main.py` (menampilkan penambahan item, katalog,
pencarian, peminjaman, perhitungan denda, dan bukti encapsulation):

![Screenshot output program](screenshot/output.png)

## Struktur Folder

```
refinagussaputra_124140126_pertemuan5/
├── latihan/
│   ├── 01_everything_is_object.py
│   ├── 01_procedural_vs_oop.py
│   ├── 02_class_object.py
│   ├── 03_inheritance.py
│   ├── 04_encapsulation.py
│   ├── 05_polymorphism.py
│   └── 06_abstract_class.py
├── tugas_perpustakaan/
│   ├── library_item.py
│   ├── member.py
│   ├── library.py
│   └── main.py
├── screenshot/
│   └── output.png
├── README.md
└── .gitignore
```