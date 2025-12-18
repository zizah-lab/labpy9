txt = "Hello World"
print("Text awal:", txt)

# 1. Hitung jumlah karakter
print("1. Jumlah karakter:", len(txt))

# 2. Ambil karakter terakhir
print("2. Karakter terakhir:", txt[-1])

# 3. Ambil karakter index ke-2 sampai ke-4 (llo)
print("3. Index 2 s/d 4:", txt[2:5])

# 4. Hilangkan spasi
tanpa_spasi = txt.replace(" ", "")
print("4. Tanpa spasi:", tanpa_spasi)

# 5. Ubah menjadi huruf besar
print("5. Huruf besar:", txt.upper())

# 6. Ubah menjadi huruf kecil
print("6. Huruf kecil:", txt.lower())

# 7. Ganti karakter H dengan J
print("7. Ganti H dengan J:", txt.replace("H", "J"))

