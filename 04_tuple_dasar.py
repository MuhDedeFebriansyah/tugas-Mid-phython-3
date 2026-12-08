"""Week 5: akses, slicing, dan unpacking tuple."""

warna = ("merah", "hijau", "biru")
print("Warna kedua:", warna[1])
print("Dua warna awal:", warna[:2])

# Koma membentuk tuple satu elemen.
tunggal = ("biru",)
print("Tuple tunggal:", tunggal)

catatan = ("Andi", 90)
nama, nilai = catatan
print(f"Nama: {nama}, nilai: {nilai}")

# Elemen tuple tidak dapat diganti melalui indeks.
# Coba hapus tanda komentar di bawah untuk melihat TypeError.
# catatan[1] = 95
