"""Week 5: menambah, menghapus, dan mengurutkan elemen list."""

buah = ["mangga", "jeruk", "apel"]
print("Awal:", buah)

buah.append("melon")
print("Setelah append:", buah)

buah.insert(1, "kiwi")
print("Setelah insert:", buah)

buah.remove("jeruk")
print("Setelah remove:", buah)

# pop() menghapus sekaligus mengembalikan elemen terakhir.
terakhir = buah.pop()
print("Hasil pop:", terakhir)
print("Setelah pop:", buah)

buah.sort()
print("Setelah sort:", buah)

buah.reverse()
print("Setelah reverse:", buah)
