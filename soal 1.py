# Nama: Muh Dede Febriansyah
# NIM: 22061058
# Soal 1 - Kartu Peserta Praktikum

# Input
nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan kelas: ")

# Proses - bersihkan dan format
nama_bersih = nama.strip().title()
kelas_bersih = kelas.strip().upper()
kode = kelas_bersih + "-" + nim[-3:]

# Output - label sejajar
print("\n=== KARTU PESERTA PRAKTIKUM ===")
print(f"Nama  : {nama_bersih}")
print(f"NIM   : {nim}")
print(f"Kelas : {kelas_bersih}")
print(f"Kode  : {kode}")