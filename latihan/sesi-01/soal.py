#!/usr/bin/env python3
"""
Sesi 01: Latihan Python Basics, Variable, Data Type, Operator
"""

print("=" * 50)
print("LATIHAN SESI 01 - PYTHON BASICS")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: Variable dan Tipe Data
# ------------------------------------------------------------------
print("\n--- Bagian 1: Variable dan Tipe Data ---")

# Contoh:
nama = "Andi"
umur = 25
tinggi_badan = 168.5
mahasiswa = True

print(f"Nama: {nama}")
print(f"Umur: {umur}")
print(f"Tinggi: {tinggi_badan}")
print(f"Status Mahasiswa: {mahasiswa}")
print(f"Tipe data nama: {type(nama)}")
print(f"Tipe data umur: {type(umur)}")
print(f"Tipe data tinggi: {type(tinggi_badan)}")
print(f"Tipe data mahasiswa: {type(mahasiswa)}")

# Latihan 1: Buat variable dengan nama kamu
# TODO: Buat 4 variable dengan nama kamu (string), umur (int), berat (float), dan pekerjaan (boolean)
# Tampilkan semuanya dengan print()

nama_kamu = "Oktaviardi"  # Ganti dengan nama kamu
umur_kamu = 30
berat_kamu = 65.5
pekerjaan_kamu = True

print(f"\nData Diri:")
print(f"Nama: {nama_kamu}")
print(f"Umur: {umur_kamu}")
print(f"Berat: {berat_kamu}")
print(f"Pekerjaan: {pekerjaan_kamu}")

# ------------------------------------------------------------------
# Bagian 2: Konversi Tipe Data
# ------------------------------------------------------------------
print("\n--- Bagian 2: Konversi Tipe Data ---")

# Contoh:
angka_str = "100"
angka_int = int(angka_str)
print(f"String '{angka_str}' -> Integer: {angka_int}")

angka_float = float(angka_int)
print(f"Integer {angka_int} -> Float: {angka_float}")

angka_kembali = int(angka_float)
print(f"Float {angka_float} -> Integer: {angka_kembali}")

# Latihan 2: Konversi tipe data
# TODO: Ubah string "3.14" menjadi float, lalu ke integer, lalu ke string kembali
angka_pi = "3.14"
pi_float = float(angka_pi)
pi_int = int(pi_float)
pi_str = str(pi_int)

print(f"\nKonversi '3.14':")
print(f"  Float: {pi_float}")
print(f"  Integer: {pi_int}")
print(f"  String: '{pi_str}'")

# ------------------------------------------------------------------
# Bagian 3: Operator Matematika
# ------------------------------------------------------------------
print("\n--- Bagian 3: Operator Matematika ---")

a = 10
b = 3

print(f"a = {a}, b = {b}")
print(f"a + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")
print(f"a / b = {a / b}")
print(f"a // b = {a // b}")
print(f"a % b = {a % b}")
print(f"a ** b = {a ** b}")

# Latihan 3: Hitung luas persegi panjang
# TODO: Buat variable panjang = 12, lebar = 8, hitung luas = panjang * lebar
panjang = 12
lebar = 8
luas = panjang * lebar

print(f"\nLuas persegi panjang ({panjang} x {lebar}): {luas}")

# ------------------------------------------------------------------
# Bagian 4: Operator Perbandingan
# ------------------------------------------------------------------
print("\n--- Bagian 4: Operator Perbandingan ---")

x = 15
y = 20

print(f"x = {x}, y = {y}")
print(f"x == y: {x == y}")
print(f"x != y: {x != y}")
print(f"x > y: {x > y}")
print(f"x < y: {x < y}")
print(f"x >= y: {x >= y}")
print(f"x <= y: {x <= y}")

# Latihan 4: Cek kelulusan
# TODO: Buat variable nilai = 75, cek apakah nilai >= 60 (lulus) dan cetak hasilnya
nilai = 75
lulus = nilai >= 60

print(f"\nNilai: {nilai}")
print(f"Lulus: {lulus}")

# ------------------------------------------------------------------
# Bagian 5: Operator Logika
# ------------------------------------------------------------------
print("\n--- Bagian 5: Operator Logika ---")

syarat1 = True
syarat2 = False

print(f"syarat1 = {syarat1}, syarat2 = {syarat2}")
print(f"syarat1 and syarat2: {syarat1 and syarat2}")
print(f"syarat1 or syarat2: {syarat1 or syarat2}")
print(f"not syarat1: {not syarat1}")

# Latihan 5: Cek syarat beasiswa
# TODO: Buat variable ipk = 3.8, aktif_organisasi = True
# Cek apakah IPK > 3.5 DAN aktif organisasi = True
ipk = 3.8
aktif_organisasi = True
dapat_beasiswa = ipk > 3.5 and aktif_organisasi

print(f"\nIPK: {ipk}")
print(f"Aktif Organisasi: {aktif_organisasi}")
print(f"Dapat Beasiswa: {dapat_beasiswa}")

# ------------------------------------------------------------------
# Bagian 6: Latihan Mandiri
# ------------------------------------------------------------------
print("\n--- Bagian 6: Latihan Mandiri ---")
print("Buat program untuk menghitungBMI (Body Mass Index)")
print("Rumus: BMI = berat(kg) / (tinggi(m))^2")
print("Kategori: Underweight < 18.5, Normal 18.5-24.9, Overweight 25-29.9, Obese >= 30")

# TODO: Lengkapi kode berikut
berat_badan = 70      # kg
tinggi_m = 1.75       # meter

bmi = berat_badan / (tinggi_m ** 2)
print(f"\nBerat: {berat_badan} kg")
print(f"Tinggi: {tinggi_m} m")
print(f"BMI: {bmi:.2f}")

if bmi < 18.5:
    kategori = "Underweight"
elif bmi < 25:
    kategori = "Normal"
elif bmi < 30:
    kategori = "Overweight"
else:
    kategori = "Obese"

print(f"Kategori: {kategori}")

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
