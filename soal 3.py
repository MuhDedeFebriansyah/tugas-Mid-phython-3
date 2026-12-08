# Nama: Muh Dede Febriansyah
# NIM: 22061058
# Soal 3 - Rata-rata Nilai

nilai = [80, 75, 90, 85, 70]

total = sum(nilai)
jumlah_data = len(nilai)
rata_rata = total / jumlah_data

print("Daftar Nilai:", nilai)
print(f"Total      : {total}")
print(f"Jumlah Data: {jumlah_data}")
print(f"Rata-rata  : {rata_rata:.2f}")

if rata_rata >= 75:
    print("Keterangan : LULUS")
else:
    print("Keterangan : TIDAK LULUS")