# Nama: Muh Dede Febriansyah
# NIM: 22061058
# Soal 2 - Nota Pembelian Paket Praktikum

produk = ("Paket Kabel", 25000)
jumlah = int(input("Masukkan jumlah: "))

nama_paket, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = subtotal * 0.10
else:
    diskon = 0

bayar = subtotal - diskon

print("\n=== NOTA PEMBELIAN ===")
print(f"Paket    : {nama_paket}")
print(f"Jumlah   : {jumlah}")
print(f"Harga    : {harga:.2f}")
print(f"Subtotal : {subtotal:.2f}")
print(f"Diskon   : {diskon:.2f}")
print(f"Bayar    : {bayar:.2f}")