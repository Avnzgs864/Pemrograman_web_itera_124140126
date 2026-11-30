"""
main.py
=======
Skrip eksekusi untuk menguji seluruh fungsionalitas Sistem Manajemen
Perpustakaan Sederhana.

Cara menjalankan:
    python main.py

Alur demonstrasi:
1. Membuat objek perpustakaan dan anggota.
2. Menambahkan beberapa ``Book`` dan ``Magazine`` ke koleksi.
3. Menampilkan katalog (semua item & hanya item tersedia).
4. Mencari item berdasarkan judul dan berdasarkan id.
5. Meminjam & mengembalikan item -> memperlihatkan perubahan status
   ketersediaan.
6. Menghitung denda (polymorphism) untuk buku dan majalah.
7. Membuktikan encapsulation (atribut private tidak bisa diakses langsung).
"""

from library_item import Book, Magazine
from library import Library
from member import Member


def cetak_judul(teks: str) -> None:
    """Mencetak judul bagian agar output mudah dibaca."""
    print("\n" + "=" * 60)
    print(teks)
    print("=" * 60)


def main() -> None:
    """Fungsi utama yang menjalankan seluruh skenario demonstrasi."""

    # ------------------------------------------------------------------ #
    # 1. Membuat perpustakaan & anggota                                   #
    # ------------------------------------------------------------------ #
    cetak_judul("1. INISIALISASI PERPUSTAKAAN & ANGGOTA")
    perpustakaan = Library("Perpustakaan Kampus ITERA")
    anggota = Member("A-01", "Refin Agus Saputra")
    print(f"Perpustakaan : {perpustakaan.nama}")
    print(f"Anggota      : {anggota}")

    # ------------------------------------------------------------------ #
    # 2. Menambahkan item (buku & majalah) ke perpustakaan                #
    # ------------------------------------------------------------------ #
    cetak_judul("2. MENAMBAHKAN ITEM KE PERPUSTAKAAN")

    # Polymorphism berjalan walau objek disimpan dalam satu list bertipe
    # LibraryItem: setiap objek tetap "tahu" method get_detail() miliknya.
    item_baru = [
        Book("B001", "Pemrograman Python untuk Pemula", 2023, "Budi Raharjo", 320),
        Book("B002", "Struktur Data & Algoritma", 2021, "Rinaldi Munir", 410),
        Magazine("M001", "Majalah Teknologi Nusantara", 2024, 57, "Media Cipta"),
        Magazine("M002", "National Geographic Indonesia", 2024, 112, "Gramedia"),
    ]

    for item in item_baru:
        berhasil = perpustakaan.tambah_item(item)
        tanda = "OK" if berhasil else "GAGAL"
        print(f"  [{tanda}] Menambah: {item.judul}")

    # Uji duplikasi id -> harus gagal ditambahkan.
    perpustakaan.tambah_item(Book("B001", "Buku Duplikat", 2024, "Anonim"))

    print(f"\nTotal item di koleksi: {perpustakaan.jumlah_item}")

    # ------------------------------------------------------------------ #
    # 3. Menampilkan katalog                                              #
    # ------------------------------------------------------------------ #
    cetak_judul("3. MENAMPILKAN KATALOG")
    perpustakaan.tampilkan_katalog()               # semua item
    perpustakaan.tampilkan_katalog(hanya_tersedia=True)  # hanya tersedia

    # ------------------------------------------------------------------ #
    # 4. Mencari item berdasarkan judul dan id                            #
    # ------------------------------------------------------------------ #
    cetak_judul("4. MENCARI ITEM")
    perpustakaan.cari_item("python")   # cari berdasarkan sebagian judul
    perpustakaan.cari_item("M001")     # cari berdasarkan id
    perpustakaan.cari_item("Kalkulus")  # contoh tidak ditemukan

    # ------------------------------------------------------------------ #
    # 5. Meminjam & mengembalikan item -> status ketersediaan berubah      #
    # ------------------------------------------------------------------ #
    cetak_judul("5. PEMINJAMAN & PENGEMBALIAN (STATUS KETERSEDIAAN)")

    print("\n>> Meminjam buku B001:")
    dipinjam = perpustakaan.pinjam_item("B001")
    if dipinjam is not None:
        anggota.tambah_pinjaman(dipinjam)
        print(f"  '{dipinjam.judul}' dipinjam oleh {anggota.nama}.")
        print(f"  Status is_dipinjam  : {dipinjam.is_dipinjam}")

    print("\n>> Mencoba meminjam B001 lagi (harus gagal):")
    perpustakaan.pinjam_item("B001")

    print("\n>> Meminjam majalah M002:")
    dipinjam2 = perpustakaan.pinjam_item("M002")
    if dipinjam2 is not None:
        anggota.tambah_pinjaman(dipinjam2)
        print(f"  '{dipinjam2.judul}' dipinjam oleh {anggota.nama}.")

    # Katalog item tersedia: B001 & M002 sekarang hilang dari daftar.
    perpustakaan.tampilkan_katalog(hanya_tersedia=True)

    print(f"\n>> Status anggota: {anggota}")

    print("\n>> Mengembalikan buku B001:")
    kembali = perpustakaan.kembalikan_item("B001")
    if kembali is not None:
        anggota.kembalikan(kembali)
        print(f"  '{kembali.judul}' telah dikembalikan.")
        print(f"  Status is_dipinjam  : {kembali.is_dipinjam}")

    perpustakaan.tampilkan_katalog(hanya_tersedia=True)

    # ------------------------------------------------------------------ #
    # 6. Menghitung denda (polymorphism antar subclass)                   #
    # ------------------------------------------------------------------ #
    cetak_judul("6. PERHITUNGAN DENDA (POLYMORPHISM)")
    buku = Book("B003", "Clean Code", 2020, "Robert C. Martin", 464)
    majalah = Magazine("M003", "Majalah Sains", 2024, 10, "Sains Media")

    print(f"  {'Jenis':<10}{'Item':<20}{'Hari':<6}{'Denda'}")
    for obj in (buku, majalah):
        # Method yang dipanggil sama, tapi hasilnya beda per tipe objek.
        denda_3 = obj.hitung_denda(3)
        denda_5 = obj.hitung_denda(5)
        print(f"  {type(obj).__name__:<10}{obj.judul:<20}{3:<6}Rp{denda_3:,}")
        print(f"  {type(obj).__name__:<10}{obj.judul:<20}{5:<6}Rp{denda_5:,}")

    print("\n  Catatan: Buku dihitung Rp1.000/hari, Majalah Rp500/hari")
    print("           dengan masa tenggang gratis 2 hari -> hasil berbeda.")

    # ------------------------------------------------------------------ #
    # 7. Membuktikan encapsulation                                        #
    # ------------------------------------------------------------------ #
    cetak_judul("7. BUKTI ENCAPSULATION")
    print("  Mengakses atribut private '__koleksi' dari luar class:")
    try:
        # Baris berikut sengaja salah -> akan memicu AttributeError.
        _ = perpustakaan.__koleksi
    except AttributeError as error:
        print(f"  AttributeError: {error}")
        print("  -> Koleksi terlindungi; akses hanya lewat method resmi.")

    print("\nSelesai. Semua fitur berhasil dijalankan.")


if __name__ == "__main__":
    main()
