nama = input ("Masukkan nama: ")
nim = input ("Masukkan NIM: ")

print("======= ANALISIS NIM ========")

dua_digit = nim[-2:]
angka = int(dua_digit)
print("Nama:", nama.title())
print("NIM:", nim)
print("Dua Digit Terakhir:", dua_digit)
if angka % 2 == 0:
    print("Jenis Bilangan: Genap.")
else:
    print("Jenis Bilangan: Ganjil.")
if angka >= 50:
    print("Kategori Angka: 50 atau lebih")
else:
    print("Kategori Angka: Kurang Dari 50")

    print("===================================")