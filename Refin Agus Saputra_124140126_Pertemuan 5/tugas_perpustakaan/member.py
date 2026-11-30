"""
member.py
=========
Berisi class ``Member``, yaitu representasi anggota perpustakaan.

Walaupun tidak diminta pada daftar method inti, class ini melengkapi sistem
agar proses peminjaman terasa realistis (anggota memiliki daftar item yang
sedang dipinjam). Class ini menerapkan **encapsulation**: daftar pinjaman
disimpan pada atribut *private* dan hanya bisa diubah lewat method resmi.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

if TYPE_CHECKING:  # pragma: no cover - hanya untuk type hint, tidak diimpor saat runtime
    from library_item import LibraryItem


class Member:
    """Anggota perpustakaan yang dapat meminjam item."""

    def __init__(self, member_id: str, nama: str) -> None:
        """Membuat anggota baru.

        Args:
            member_id: ID unik anggota (contoh: "M-01").
            nama: Nama lengkap anggota.
        """
        # Encapsulation (protected): ID anggota.
        self._member_id = member_id
        # Encapsulation (private): nama dan daftar pinjaman tidak bisa diubah
        # sembarangan dari luar class.
        self.__nama = nama
        self.__pinjaman: List["LibraryItem"] = []

    # --------------------- property (read-only) --------------------- #
    @property
    def member_id(self) -> str:
        """ID unik anggota (read-only)."""
        return self._member_id

    @property
    def nama(self) -> str:
        """Nama anggota (read-only)."""
        return self.__nama

    @property
    def jumlah_pinjaman(self) -> int:
        """Banyaknya item yang sedang dipinjam anggota ini."""
        return len(self.__pinjaman)

    # --------------------------- operasi ---------------------------- #
    def tambah_pinjaman(self, item: "LibraryItem") -> None:
        """Mencatat sebuah item sebagai pinjaman anggota."""
        self.__pinjaman.append(item)

    def kembalikan(self, item: "LibraryItem") -> bool:
        """Menghapus item dari daftar pinjaman.

        Returns:
            ``True`` jika item memang sedang dipinjam, ``False`` jika tidak.
        """
        if item in self.__pinjaman:
            self.__pinjaman.remove(item)
            return True
        return False

    def daftar_pinjaman(self) -> List["LibraryItem"]:
        """Mengembalikan salinan daftar pinjaman.

        Sengaja mengembalikan *copy* agar list private tidak bisa dimodifikasi
        langsung dari luar (menjaga encapsulation).
        """
        return list(self.__pinjaman)

    def __str__(self) -> str:
        """Representasi string anggota."""
        return (
            f"Member[{self._member_id}] {self.__nama} "
            f"({self.jumlah_pinjaman} item dipinjam)"
        )
