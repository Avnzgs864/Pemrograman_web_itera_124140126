"""
04_encapsulation.py
===================
Materi *encapsulation* (pembungkusan): menyembunyikan data internal objek
agar tidak bisa diubah sembarangan dari luar, lalu menyediakan akses
terkontrol lewat method/property.

Konvensi Python:
- ``nama``    -> atribut publik (bebas diakses).
- ``_nama``   -> protected (sebaiknya hanya dipakai internal/subclass).
- ``__nama``  -> private (name mangling, tidak dapat diakses langsung).

Tujuan latihan: membuat class rekening dengan saldo terproteksi.
"""


class RekeningBank:
    """Rekening dengan saldo private yang hanya bisa diubah via method."""

    def __init__(self, pemilik: str, saldo_awal: int = 0) -> None:
        self.pemilik = pemilik
        # Atribut private: tidak bisa diakses langsung dari luar.
        self.__saldo = saldo_awal

    @property
    def saldo(self) -> int:
        """Saldo hanya bisa dibaca (read-only), bukan ditimpa langsung."""
        return self.__saldo

    def setor(self, jumlah: int) -> None:
        """Menambah saldo dengan validasi."""
        if jumlah <= 0:
            raise ValueError("Jumlah setor harus lebih dari 0.")
        self.__saldo += jumlah
        print(f"  Setor Rp{jumlah:,} berhasil. Saldo: Rp{self.__saldo:,}")

    def tarik(self, jumlah: int) -> None:
        """Mengurangi saldo dengan validasi saldo cukup."""
        if jumlah <= 0:
            raise ValueError("Jumlah tarik harus lebih dari 0.")
        if jumlah > self.__saldo:
            print("  ! Saldo tidak cukup.")
            return
        self.__saldo -= jumlah
        print(f"  Tarik Rp{jumlah:,} berhasil. Saldo: Rp{self.__saldo:,}")


def main() -> None:
    rekening = RekeningBank("Refin", 100_000)

    print(f"Saldo awal {rekening.pemilik}: Rp{rekening.saldo:,}")
    print("\nMelakukan transaksi:")
    rekening.setor(50_000)
    rekening.tarik(30_000)
    rekening.tarik(999_999)  # gagal karena saldo kurang

    print("\nMencoba mengakses atribut private langsung:")
    try:
        _ = rekening.__saldo
    except AttributeError as error:
        print(f"  AttributeError: {error}")
        print("  -> Saldo terlindungi (encapsulation bekerja).")


if __name__ == "__main__":
    main()
