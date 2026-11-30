"""
01_everything_is_object.py
==========================
Di Python, hampir semua hal adalah objek: angka, string, list, fungsi,
bahkan sebuah class. Setiap objek punya tipe dan punya method.

Tujuan latihan: membuktikan bahwa nilai sehari-hari pun sebenarnya objek.
"""


def main() -> None:
    contoh = [42, 3.14, "halo", [1, 2, 3], {"a": 1}, (1, 2), {1, 2}]

    print("Nilai dan tipe objeknya:")
    for nilai in contoh:
        print(f"  {str(nilai):<12} -> tipe: {type(nilai).__name__}")

    # Karena semuanya objek, kita bisa memanggil method-nya.
    teks = "  Python adalah Objek  "
    print("\nContoh memanggil method milik objek string:")
    print(f"  asli           : {repr(teks)}")
    print(f"  .strip()       : {repr(teks.strip())}")
    print(f"  .upper()       : {repr(teks.strip().upper())}")
    print(f"  .replace(...)  : {repr(teks.strip().replace('Objek', 'OOP'))}")

    # Bahkan angka pun memiliki method.
    angka = 255
    print("\nAngka juga objek dan punya method:")
    print(f"  (255).bit_length() = {angka.bit_length()}")


if __name__ == "__main__":
    main()
