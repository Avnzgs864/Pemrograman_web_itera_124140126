"""
01_procedural_vs_oop.py
=======================
Perbandingan gaya *procedural* dan gaya *object-oriented* untuk masalah
yang sama: menghitung luas dan keliling beberapa persegi panjang.

Tujuan latihan: merasakan perbedaan cara berpikir kedua paradigma.
"""


# --------------------------------------------------------------------- #
# Pendekatan PROCEDURAL: data dan fungsi terpisah, data dikirim sebagai  #
# argumen (dictionary).                                                  #
# --------------------------------------------------------------------- #
def luas_procedural(persegi: dict) -> float:
    return persegi["panjang"] * persegi["lebar"]


def keliling_procedural(persegi: dict) -> float:
    return 2 * (persegi["panjang"] + persegi["lebar"])


# --------------------------------------------------------------------- #
# Pendekatan OOP: data dan perilaku dibungkus dalam satu class.          #
# --------------------------------------------------------------------- #
class PersegiPanjang:
    """Persegi panjang dengan method untuk luas dan keliling."""

    def __init__(self, panjang: float, lebar: float) -> None:
        self.panjang = panjang
        self.lebar = lebar

    def luas(self) -> float:
        return self.panjang * self.lebar

    def keliling(self) -> float:
        return 2 * (self.panjang + self.lebar)


def main() -> None:
    print("== Procedural ==")
    data = {"panjang": 8, "lebar": 5}
    print(f"  Luas     : {luas_procedural(data)}")
    print(f"  Keliling : {keliling_procedural(data)}")

    print("\n== Object-Oriented ==")
    kotak = PersegiPanjang(8, 5)
    print(f"  Luas     : {kotak.luas()}")
    print(f"  Keliling : {kotak.keliling()}")
    print("\n  Pada OOP, data dan method pembuatnya menyatu dalam satu objek.")


if __name__ == "__main__":
    main()
