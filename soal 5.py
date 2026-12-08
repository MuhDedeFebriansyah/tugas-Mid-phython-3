# Nama: Muh Dede Febriansyah
# NIM: 22061058
# Soal 5 - Hitung Jumlah Lulus

nilai = [80, 75, 90, 85, 70]

lulus = 0
tidak_lulus = 0

for n in nilai:
    if n >= 75:
        lulus += 1
    else:
        tidak_lulus += 1

print("Daftar Nilai:", nilai)
print(f"Jumlah Lulus     : {lulus} orang")
print(f"Jumlah Tidak Lulus: {tidak_lulus} orang")
print(f"Total Mahasiswa  : {len(nilai)} orang")