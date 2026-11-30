"""
library.py
==========
Berisi class ``Library`` yang menyimpan dan mengelola koleksi item
perpustakaan.

Fitur utama:
- ``tambah_item()``       : menambahkan item baru ke koleksi.
- ``tampilkan_katalog()`` : menampilkan daftar item (semua / hanya tersedia).
- ``cari_item()``         : mencari item berdasarkan judul **atau** id.
- ``pinjam_item()``       : meminjam item (mengubah statusnya).
- ``kembalikan_item()``   : mengembalikan item yang dipinjam.

Encapsulation diterapkan dengan menyimpan koleksi pada atribut *private*
``__koleksi`` sehingga tidak ada kode luar yang bisa mengubahnya secara
langsung; semua akses harus lewat method yang sudah divalidasi.
"""

from __future__ import annotations

from typing import List, Optional

from library_item import LibraryItem


class Library:
    """Mengelola koleksi item perpustakaan."""

    def __init__(self, nama: str = "Perpustakaan ITERA") -> None:
        """Membuat objek perpustakaan.

        Args:
            nama: Nama perpustakaan (opsional).
        """
        self._nama = nama
        # Encapsulation (private): koleksi item hanya dikelola lewat method
        # di dalam class ini (name mangling -> _Library__koleksi).
        self.__koleksi: List[LibraryItem] = []

    # --------------------------- property --------------------------- #
    @property
    def nama(self) -> str:
        """Nama perpustakaan (read-only)."""
        return self._nama

    @property
    def jumlah_item(self) -> int:
        """Total jumlah item yang tersimpan di koleksi."""
        return len(self.__koleksi)

    # --------------------------- helper ----------------------------- #
    def __cari_by_id(self, item_id: str) -> Optional[LibraryItem]:
        """Mencari item berdasarkan id (helper internal, private).

        Returns:
            Objek ``LibraryItem`` bila ditemukan, atau ``None``.
        """
        for item in self.__koleksi:
            if item.id.lower() == str(item_id).lower():
                return item
        return None

    # ---------------------- operasi utama --------------------------- #
    def tambah_item(self, item: LibraryItem) -> bool:
        """Menambahkan item ke koleksi perpustakaan.

        Args:
            item: Objek turunan ``LibraryItem`` (mis. ``Book``/``Magazine``).

        Returns:
            ``True`` jika berhasil ditambahkan, ``False`` jika id sudah ada.

        Raises:
            TypeError: Jika ``item`` bukan objek ``LibraryItem``.
        """
        if not isinstance(item, LibraryItem):
            raise TypeError("Hanya objek LibraryItem yang boleh ditambahkan.")

        # Cegah duplikasi ID.
        if self.__cari_by_id(item.id) is not None:
            print(f"  ! Gagal menambah '{item.judul}': id '{item.id}' sudah ada.")
            return False

        self.__koleksi.append(item)
        return True

    def tampilkan_katalog(self, hanya_tersedia: bool = False) -> List[LibraryItem]:
        """Menampilkan katalog item perpustakaan.

        Args:
            hanya_tersedia: Jika ``True``, hanya tampilkan item yang
                belum dipinjam.

        Returns:
            Daftar item yang ditampilkan (untuk pemakaian lebih lanjut).
        """
        daftar = [
            item for item in self.__koleksi
            if (not hanya_tersedia) or (not item.is_dipinjam)
        ]

        judul_katalog = "Katalog Item Tersedia" if hanya_tersedia else "Katalog Semua Item"
        print(f"\n=== {judul_katalog} - {self._nama} ===")
        if not daftar:
            print("  (tidak ada item untuk ditampilkan)")
        else:
            # Polymorphism: memanggil get_detail() yang formatnya berbeda
            # tergantung tipe objek (Book / Magazine).
            for nomor, item in enumerate(daftar, start=1):
                print(f"  {nomor}. {item.get_detail()}")
        print(f"  Total ditampilkan: {len(daftar)} item")
        return daftar

    def cari_item(self, kata_kunci: str) -> List[LibraryItem]:
        """Mencari item berdasarkan **judul atau id**.

        Pencarian tidak membedakan huruf besar/kecil dan bersifat
        *substring* (kata kunci boleh sebagian).

        Args:
            kata_kunci: Teks judul atau id yang dicari.

        Returns:
            Daftar item yang cocok (bisa kosong bila tidak ditemukan).
        """
        kunci = str(kata_kunci).lower()
        hasil = [
            item for item in self.__koleksi
            if (kunci in item.judul.lower()) or (kunci in item.id.lower())
        ]

        print(f"\n=== Hasil Pencarian: '{kata_kunci}' ===")
        if not hasil:
            print("  (item tidak ditemukan)")
        else:
            for item in hasil:
                print(f"  -> {item.get_detail()}")
        return hasil

    def pinjam_item(self, item_id: str) -> Optional[LibraryItem]:
        """Meminjam item berdasarkan id.

        Returns:
            Objek item yang dipinjam, atau ``None`` bila gagal
            (tidak ada / sudah dipinjam).
        """
        item = self.__cari_by_id(item_id)
        if item is None:
            print(f"  ! Item dengan id '{item_id}' tidak ditemukan.")
            return None
        if item.is_dipinjam:
            print(f"  ! Item '{item.judul}' sedang dipinjam orang lain.")
            return None

        item.is_dipinjam = True  # lewat setter property (encapsulation)
        return item

    def kembalikan_item(self, item_id: str) -> Optional[LibraryItem]:
        """Mengembalikan item berdasarkan id.

        Returns:
            Objek item yang dikembalikan, atau ``None`` bila gagal.
        """
        item = self.__cari_by_id(item_id)
        if item is None:
            print(f"  ! Item dengan id '{item_id}' tidak ditemukan.")
            return None
        if not item.is_dipinjam:
            print(f"  ! Item '{item.judul}' memang tidak sedang dipinjam.")
            return None

        item.is_dipinjam = False
        return item
