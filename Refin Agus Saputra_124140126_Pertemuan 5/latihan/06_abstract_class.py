"""
06_abstract_class.py
====================
Materi *abstract class*: class yang tidak bisa diinstansiasi langsung dan
hanya berfungsi sebagai "kontrak" bagi subclass-nya. Di Python dibuat
dengan mewarisi ``ABC`` (Abstract Base Class) dan menghias method dengan
``@abstractmethod``.

Manfaat: memaksa setiap subclass mengimplementasikan method tertentu,
sehingga struktur program lebih konsisten.

Tujuan latihan: membuat abstract class Kendaraan dan dua implementasinya.
"""

from abc import ABC, abstractmethod


class Kendaraan(ABC):
    """Abstract class: blueprint kendaraan. Tidak bisa dibuat langsung."""

    def __init__(self, nama: str) -> None:
        self.nama = nama

    @abstractmethod
    def jumlah_roda(self) -> int:
        """WAJIB diimplementasikan oleh setiap subclass."""
        raise NotImplementedError

    @abstractmethod
    def bahan_bakar(self) -> str:
        """WAJIB diimplementasikan oleh setiap subclass."""
        raise NotImplementedError

    def deskripsi(self) -> str:
        """Method konkret yang bisa langsung dipakai semua subclass."""
        return (
            f"{self.nama} beroda {self.jumlah_roda()} "
            f"berbahan bakar {self.bahan_bakar()}"
        )


class Mobil(Kendaraan):
    def jumlah_roda(self) -> int:
        return 4

    def bahan_bakar(self) -> str:
        return "bensin"


class Motor(Kendaraan):
    def jumlah_roda(self) -> int:
        return 2

    def bahan_bakar(self) -> str:
        return "pertalite"


def main() -> None:
    print("Objek konkret:")
    print(f"  {Mobil('Toyota Avanza').deskripsi()}")
    print(f"  {Motor('Honda Beat').deskripsi()}")

    print("\nMencoba menginstansiasi abstract class langsung:")
    try:
        _ = Kendaraan("Kendaraan aneh")
    except TypeError as error:
        print(f"  TypeError: {error}")
        print("  -> Abstract class tidak bisa dibuat objeknya.")


if __name__ == "__main__":
    main()
