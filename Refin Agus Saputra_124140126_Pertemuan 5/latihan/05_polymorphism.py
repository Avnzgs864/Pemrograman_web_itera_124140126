"""
05_polymorphism.py
==================
Materi *polymorphism*: satu nama method yang sama dapat memiliki
perilaku berbeda tergantung objek yang menjalankannya.

Bentuk yang umum di Python adalah *method overriding*: subclass menimpa
method milik parent-nya.

Tujuan latihan: memanggil method ``hitung_luas()`` yang sama pada bangun
datar berbeda-beda.
"""

import math


class BangunDatar:
    """Base class sederhana untuk bangun datar."""

    def hitung_luas(self) -> float:
        """Method dasar; akan di-override oleh tiap subclass."""
        return 0.0

    def nama(self) -> str:
        """Nama bangun datar."""
        return "Bangun Datar"


class Persegi(BangunDatar):
    def __init__(self, sisi: float) -> None:
        self.sisi = sisi

    def nama(self) -> str:
        return "Persegi"

    def hitung_luas(self) -> float:
        return self.sisi ** 2


class Lingkaran(BangunDatar):
    def __init__(self, jari_jari: float) -> None:
        self.jari_jari = jari_jari

    def nama(self) -> str:
        return "Lingkaran"

    def hitung_luas(self) -> float:
        return round(math.pi * self.jari_jari ** 2, 2)


class Segitiga(BangunDatar):
    def __init__(self, alas: float, tinggi: float) -> None:
        self.alas = alas
        self.tinggi = tinggi

    def nama(self) -> str:
        return "Segitiga"

    def hitung_luas(self) -> float:
        return 0.5 * self.alas * self.tinggi


def main() -> None:
    bangun_bangun = [Persegi(4), Lingkaran(7), Segitiga(6, 8)]

    print("Memanggil method hitung_luas() yang sama pada objek berbeda:")
    for bangun in bangun_bangun:
        # Satu pemanggilan, hasil menyesuaikan tipe objek (polymorphism).
        print(f"  {bangun.nama():<12} luas = {bangun.hitung_luas()}")


if __name__ == "__main__":
    main()
