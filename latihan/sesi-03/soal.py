#!/usr/bin/env python3
"""
Sesi 03: Latihan Conditional & Looping
"""

print("=" * 50)
print("LATIHAN SESI 03 - CONDITIONAL & LOOPING")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: Conditional (If-Elif-Else)
# ------------------------------------------------------------------
print("\n--- Bagian 1: Conditional ---")

nilai = 85

if nilai >= 90:
    grade = "A"
elif nilai >= 80:
    grade = "B"
elif nilai >= 70:
    grade = "C"
elif nilai >= 60:
    grade = "D"
else:
    grade = "E"

print(f"Nilai: {nilai}, Grade: {grade}")

# Latihan 1: Cek bilangan ganjil/genap
# TODO: Buat bilangan = 17, cek apakah ganjil atau genap
bilangan = 17
if bilangan % 2 == 0:
    jenis = "Genap"
else:
    jenis = "Ganjil"

print(f"\nBilangan {bilangan} adalah bilangan {jenis}")

# Latihan 2: Cek usia dan tinggi untuk wahana
# TODO: Cek apakah bisa menaiki wahana (usia >= 12 DAN tinggi >= 150)
usia = 15
tinggi = 155
bisa_naik = usia >= 12 and tinggi >= 150

print(f"\nUsia: {usia}, Tinggi: {tinggi}")
print(f"Bisa menaiki wahana: {bisa_naik}")

# ------------------------------------------------------------------
# Bagian 2: For Loop dengan Range
# ------------------------------------------------------------------
print("\n--- Bagian 2: For Loop dengan Range ---")

# Contoh
for i in range(5):
    print(f"  Iterasi ke-{i}")

for i in range(1, 11):
    print(f"  {i}^2 = {i ** 2}")

# Latihan 3: Hitung jumlah bilangan genap dari 1 sampai 20
# TODO: Gunakan for loop untuk menghitung jumlah bilangan genap 1-20
jumlah_genap = 0
for i in range(1, 21):
    if i % 2 == 0:
        jumlah_genap += i

print(f"\nJumlah bilangan genap 1-20: {jumlah_genap}")

# ------------------------------------------------------------------
# Bagian 3: For Loop dengan List
# ------------------------------------------------------------------
print("\n--- Bagian 3: For Loop dengan List ---")

buah = ["apel", "jeruk", "mangga", "pisang"]

for b in buah:
    print(f"  Buah: {b}, Panjang: {len(b)}")

# Latihan 4: Cari buah terpanjang
# TODO: Dari list buah, cari yang memiliki nama terpanjang
buah_terpanjang = ""
for b in buah:
    if len(b) > len(buah_terpanjang):
        buah_terpanjang = b

print(f"\nBuah terpanjang: {buah_terpanjang} ({len(buah_terpanjang)} huruf)")

# ------------------------------------------------------------------
# Bagian 4: For Loop dengan Enumerate
# ------------------------------------------------------------------
print("\n--- Bagian 4: For Loop dengan Enumerate ---")

siswa = ["Andi", "Budi", "Citra", "Dewi"]

for index, nama in enumerate(siswa, 1):
    print(f"  Siswa {index}: {nama}")

# Latihan 5: Tampilkan hanya siswa dengan nama lebih dari 4 huruf
# TODO: Gunakan enumerate untuk menampilkan siswa dengan nama > 4 huruf
print(f"\nSiswa dengan nama > 4 huruf:")
for index, nama in enumerate(siswa, 1):
    if len(nama) > 4:
        print(f"  Siswa {index}: {nama}")

# ------------------------------------------------------------------
# Bagian 5: While Loop
# ------------------------------------------------------------------
print("\n--- Bagian 5: While Loop ---")

count = 1
while count <= 5:
    print(f"  Count: {count}")
    count += 1

# Latihan 6: Tebak angka sederhana
# TODO: Buat loop while yang berhenti jika tebakan == 10
# Tampilkan "Tebakan benar!" saat berhenti
print("\n--- Simulasi Tebak Angka ---")
tebakan = 0
percobaan = 0

while tebakan != 10:
    percobaan += 1
    tebakan = percobaan  # Simulasi: tebakan naik setiap percobaan
    print(f"  Percobaan {percobaan}: tebakan = {tebakan}")

print(f"Tebakan benar! Butuh {percobaan} percobaan.")

# ------------------------------------------------------------------
# Bagian 6: Break dan Continue
# ------------------------------------------------------------------
print("\n--- Bagian 6: Break dan Continue ---")

# Contoh break
for i in range(10):
    if i == 5:
        break
    print(f"  Break example: {i}")

# Contoh continue
for i in range(10):
    if i % 2 == 0:
        continue
    print(f"  Continue example (ganjil): {i}")

# Latihan 7: Cari bilangan prima sampai 50
# TODO: Tampilkan semua bilangan prima dari 1 sampai 50
print(f"\nBilangan prima 1-50:")
for num in range(2, 51):
    is_prima = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prima = False
            break
    if is_prima:
        print(f"  {num}", end=" ")
print()

# ------------------------------------------------------------------
# Bagian 7: Nested Loop
# ------------------------------------------------------------------
print("\n--- Bagian 7: Nested Loop ---")

# Contoh: Tabel perkalian 1-5
print("Tabel Perkalian:")
for i in range(1, 6):
    for j in range(1, 11):
        hasil = i * j
        print(f"  {i} x {j} = {hasil}", end="  ")
    print()

# ------------------------------------------------------------------
# Bagian 8: Latihan Mandiri - Pattern
# ------------------------------------------------------------------
print("\n--- Bagian 8: Latihan Mandiri - Pattern ---")
print("Buat pola bintang segitiga siku-siku:")

# TODO: Buat pola segitiga dengan 5 baris
# Contoh output:
# *
# **
# ***
# ****
# *****
for i in range(1, 6):
    print("  " + "*" * i)

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
