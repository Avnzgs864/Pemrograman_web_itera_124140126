"""
library_item.py
===============
Berisi abstract class ``LibraryItem`` beserta dua subclass konkretnya,
yaitu ``Book`` (buku) dan ``Magazine`` (majalah).

Modul ini menunjukkan penerapan pilar-pilar OOP:

- **Abstraction**  : ``LibraryItem`` adalah abstract class (turunan ``ABC``)
  sehingga tidak dapat diinstansiasi langsung dan hanya menyediakan
  "kontrak" berupa method abstrak yang wajib diisi oleh subclass.
- **Inheritance**  : ``Book`` dan ``Magazine`` mewarisi ``LibraryItem``
  sehingga mendapatkan seluruh atribut & perilaku dasarnya.
- **Encapsulation** : data penting dilindungi. Atribut umum memakai konvensi
  *protected* (``_id``, ``_judul``), sedangkan status peminjaman memakai
  *private* (``__dipinjam`` -> name mangling) dan hanya diakses lewat property.
- **Polymorphism** : method ``get_detail()`` dan ``hitung_denda()`` di-override
  oleh tiap subclass dengan perilaku yang berbeda.
"""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Class abstrak yang menjadi dasar semua item perpustakaan.

    Class ini tidak bisa dibuat objeknya secara langsung (``LibraryItem(...)``
    akan error) dan hanya boleh dipakai sebagai parent dari subclass.
    """

    def __init__(self, item_id: str, judul: str, tahun: int) -> None:
        """Inisialisasi atribut dasar setiap item perpustakaan.

        Args:
            item_id: ID unik item (contoh: "B001", "M001").
            judul: Judul item.
            tahun: Tahun terbit item.
        """
        # Encapsulation (protected): hanya diakses class ini + subclass-nya.
        self._id = item_id
        self._judul = judul
        self._tahun = tahun

        # Encapsulation (private): name-mangling menjadi _LibraryItem__dipinjam.
        # Dari luar class tidak bisa diakses langsung -> harus lewat property.
        self.__dipinjam = False

    # ------------------------------------------------------------------ #
    # Abstract methods (kontrak yang WAJIB diimplementasi tiap subclass)  #
    # ------------------------------------------------------------------ #
    @abstractmethod
    def get_detail(self) -> str:
        """Mengembalikan detail lengkap item dalam bentuk string.

        Tiap subclass wajib memberikan format detailnya sendiri
        (inilah sumber utama perilaku *polymorphism*).
        """
        raise NotImplementedError

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung besar denda keterlambatan (dalam rupiah).

        Args:
            hari_terlambat: Jumlah hari keterlambatan pengembalian.

        Returns:
            Total denda dalam satuan rupiah. Setiap subclass boleh memakai
            tarif/aturan yang berbeda.
        """
        raise NotImplementedError

    # ------------------------------------------------------------------ #
    # Property decorator -> menerapkan encapsulation                      #
    # ------------------------------------------------------------------ #
    @property
    def is_dipinjam(self) -> bool:
        """Status apakah item sedang dipinjam (read-only dari luar)."""
        return self.__dipinjam

    @is_dipinjam.setter
    def is_dipinjam(self, status: bool) -> None:
        """Mengubah status peminjaman dengan validasi data.

        Setter ini menjaga agar atribut private selalu berisi nilai boolean
        yang valid (data integrity).
        """
        if not isinstance(status, bool):
            raise ValueError("Status peminjaman harus bernilai boolean.")
        self.__dipinjam = status

    @property
    def id(self) -> str:
        """ID item (read-only)."""
        return self._id

    @property
    def judul(self) -> str:
        """Judul item (read-only)."""
        return self._judul

    # ------------------------------------------------------------------ #
    # Method umum (dipakai bersama oleh semua subclass)                   #
    # ------------------------------------------------------------------ #
    def status_ketersediaan(self) -> str:
        """Mengembalikan teks status ketersediaan item."""
        return "Dipinjam" if self.__dipinjam else "Tersedia"

    def _info_dasar(self) -> str:
        """Bagian info dasar yang dipakai ulang oleh ``get_detail()`` subclass."""
        return (
            f"[{self._id}] {self._judul} ({self._tahun}) "
            f"- {self.status_ketersediaan()}"
        )

    def __str__(self) -> str:  # pragma: no cover - presentasi
        """Representasi string default memakai ``get_detail()`` (polimorfik)."""
        return self.get_detail()


class Book(LibraryItem):
    """Item perpustakaan berupa **buku**.

    Mewarisi ``LibraryItem`` dan mengimplementasikan ``get_detail()`` serta
    ``hitung_denda()`` dengan aturan khusus buku.
    """

    # Tarif denda buku per hari (rupiah).
    TARIF_DENDA_PER_HARI = 1000

    def __init__(
        self,
        item_id: str,
        judul: str,
        tahun: int,
        penulis: str,
        jumlah_halaman: int = 0,
    ) -> None:
        """Membuat objek buku.

        Args:
            item_id: ID unik buku.
            judul: Judul buku.
            tahun: Tahun terbit.
            penulis: Nama penulis buku.
            jumlah_halaman: Jumlah halaman (opsional).
        """
        # Memanggil constructor parent -> penerapan inheritance.
        super().__init__(item_id, judul, tahun)
        self._penulis = penulis
        self._jumlah_halaman = jumlah_halaman

    @property
    def penulis(self) -> str:
        """Nama penulis buku (read-only)."""
        return self._penulis

    def get_detail(self) -> str:
        """Return detail buku (override dari ``LibraryItem``)."""
        return (
            f"{self._info_dasar()} | Buku | Penulis: {self._penulis} "
            f"| {self._jumlah_halaman} halaman"
        )

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Denda buku = hari terlambat x tarif per hari."""
        return max(hari_terlambat, 0) * self.TARIF_DENDA_PER_HARI


class Magazine(LibraryItem):
    """Item perpustakaan berupa **majalah**.

    Aturan denda majalah berbeda dari buku, sehingga method
    ``hitung_denda()`` di-override dengan rumus tersendiri.
    """

    # Tarif denda majalah per hari (rupiah), lebih murah dari buku.
    TARIF_DENDA_PER_HARI = 500
    # Masa tenggang (grace period) gratis, dalam hari.
    MASA_TENGGANG_HARI = 2

    def __init__(
        self,
        item_id: str,
        judul: str,
        tahun: int,
        edisi: int,
        penerbit: str = "-",
    ) -> None:
        """Membuat objek majalah.

        Args:
            item_id: ID unik majalah.
            judul: Judul majalah.
            tahun: Tahun terbit.
            edisi: Nomor edisi majalah.
            penerbit: Nama penerbit (opsional).
        """
        super().__init__(item_id, judul, tahun)
        self._edisi = edisi
        self._penerbit = penerbit

    @property
    def edisi(self) -> int:
        """Nomor edisi majalah (read-only)."""
        return self._edisi

    def get_detail(self) -> str:
        """Return detail majalah (override dari ``LibraryItem``)."""
        return (
            f"{self._info_dasar()} | Majalah | Edisi: {self._edisi} "
            f"| Penerbit: {self._penerbit}"
        )

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Denda majalah = (hari terlambat - masa tenggang) x tarif per hari.

        Majalah memberi masa tenggang gratis 2 hari, berbeda dengan buku.
        """
        hari_berbayar = max(hari_terlambat - self.MASA_TENGGANG_HARI, 0)
        return hari_berbayar * self.TARIF_DENDA_PER_HARI
