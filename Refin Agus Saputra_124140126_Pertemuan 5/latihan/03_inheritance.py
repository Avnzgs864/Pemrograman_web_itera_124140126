"""
03_inheritance.py
=================
Materi *inheritance* (pewarisan): sebuah class (subclass/child) dapat
mewarisi atribut dan method dari class lain (superclass/parent), lalu
menambah atau mengubah perilakunya.

Tujuan latihan: membuat hierarki class sederhana Hewan -> Kucing/Anjing.
"""


class Hewan:
    """Superclass: sifat umum semua hewan."""

    def __init__(self, nama: str) -> None:
        self.nama = nama

    def bersuara(self) -> str:
        """Suara default (akan di-override oleh subclass)."""
        return "..."

    def info(self) -> str:
        return f"{self.nama} bersuara '{self.bersuara()}'"


class Kucing(Hewan):
    """Subclass Kucing: mewarisi Hewan dan mengubah method bersuara()."""

    def bersuara(self) -> str:
        return "Meong"


class Anjing(Hewan):
    """Subclass Anjing: mewarisi Hewan dan mengubah method bersuara()."""

    def bersuara(self) -> str:
        return "Guk guk"


def main() -> None:
    hewan = Hewan("Hewan abstrak")
    kucing = Kucing("Kitty")
    anjing = Anjing("Rex")

    print("Hasil pemanggilan method yang diwarisi:")
    for obj in (hewan, kucing, anjing):
        print(f"  {obj.info()}")

    print("\nCek pewarisan dengan isinstance():")
    print(f"  isinstance(kucing, Hewan) ? {isinstance(kucing, Hewan)}")
    print(f"  issubclass(Kucing, Hewan) ? {issubclass(Kucing, Hewan)}")


if __name__ == "__main__":
    main()
