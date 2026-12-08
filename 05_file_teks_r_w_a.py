"""Week 5: tulis, baca, lalu tambah satu baris pada file teks."""

from pathlib import Path


# Simpan file latihan di folder hasil_demo di samping program ini.
folder = Path(__file__).resolve().parent / "hasil_demo"
folder.mkdir(exist_ok=True)
lokasi_file = folder / "daftar_nama.txt"

# w membuat file baru atau mengosongkan isi lama sebelum menulis.
with open(lokasi_file, "w", encoding="utf-8") as file:
    file.write("Andi\n")
    file.write("Budi\n")

with open(lokasi_file, "r", encoding="utf-8") as file:
    print("Isi setelah mode w:")
    print(file.read(), end="")

# a menambah di akhir tanpa menghapus isi yang sudah ada.
with open(lokasi_file, "a", encoding="utf-8") as file:
    file.write("Citra\n")

with open(lokasi_file, "r", encoding="utf-8") as file:
    print("\nIsi setelah mode a:")
    print(file.read(), end="")

print("\nFile: hasil_demo/daftar_nama.txt")
