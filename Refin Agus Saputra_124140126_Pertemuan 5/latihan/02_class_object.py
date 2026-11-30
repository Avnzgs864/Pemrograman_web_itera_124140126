"""
02_class_object.py
==================
Materi dasar class dan object:
- ``class`` adalah cetak biru (blueprint).
- ``object`` (instance) adalah wujud nyata yang dibuat dari class.
- ``__init__`` adalah constructor yang dijalankan saat objek dibuat.
- ``self`` merujuk pada objek yang sedang dipakai.

Tujuan latihan: membuat class sederhana beserta beberapa objeknya.
"""


class Mahasiswa:
    """Contoh class sederhana yang mewakili seorang mahasiswa."""

    # Atribut class: dimiliki bersama semua objek (nilai default).
    kampus = "Institut Teknologi Sumatera"

    def __init__(self, nama: str, nim: str, prodi: str) -> None:
        """Constructor: mengisi atribut instance saat objek dibuat."""
        self.nama = nama      # atribut instance
        self.nim = nim
        self.prodi = prodi

    def perkenalan(self) -> str:
        """Method yang mengembalikan kalimat perkenalan."""
        return f"Halo, saya {self.nama} ({self.nim}) dari {self.prodi}."

    def __str__(self) -> str:
        return f"Mahasiswa({self.nama}, {self.nim})"


def main() -> None:
    # Membuat dua object dari satu class yang sama.
    mhs1 = Mahasiswa("Refin Agus Saputra", "124140126", "Teknik Informatika")
    mhs2 = Mahasiswa("Budi Santoso", "124140127", "Sistem Informasi")

    print("Identitas objek:")
    print(f"  mhs1 -> {mhs1}")
    print(f"  mhs2 -> {mhs2}")

    print("\nMemanggil method perkenalan():")
    print(f"  {mhs1.perkenalan()}")
    print(f"  {mhs2.perkenalan()}")

    print("\nAtribut class 'kampus' (milik bersama):")
    print(f"  {mhs1.kampus}")

    print("\nMembuktikan mhs1 dan mhs2 adalah objek berbeda:")
    print(f"  mhs1 is mhs2 ? {mhs1 is mhs2}")


if __name__ == "__main__":
    main()
