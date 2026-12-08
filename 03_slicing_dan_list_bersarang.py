"""Week 5: mengambil potongan list dan mengakses list bersarang."""

angka = [10, 20, 30, 40, 50]

# Batas akhir tidak ikut. [1:4] mengambil indeks 1, 2, dan 3.
print("angka[1:4]:", angka[1:4])
print("angka[:2]:", angka[:2])
print("angka[::2]:", angka[::2])

data = [["Andi", 20], ["Budi", 21]]
print("Baris pertama:", data[0])
print("Nama pada baris kedua:", data[1][0])

# Indeks pertama memilih baris, indeks kedua memilih elemen dalam baris.
data[1][1] = 22
print("Setelah umur Budi diubah:", data)
