#!/usr/bin/env python3
"""
Sesi 04: Latihan Function & Lambda
"""

print("=" * 50)
print("LATIHAN SESI 04 - FUNCTION & LAMBDA")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: Function Dasar
# ------------------------------------------------------------------
print("\n--- Bagian 1: Function Dasar ---")

# Contoh
def sapa(nama):
    return f"Halo, {nama}!"

print(sapa("Andi"))

def tambah(a, b):
    return a + b

print(f"3 + 5 = {tambah(3, 5)}")

# Latihan 1: Buat function untuk menghitung luas persegi
# TODO: Buat function luas_persegi(sisi) yang return sisi ** 2
def luas_persegi(sisi):
    return sisi ** 2

print(f"\nLuas persegi (sisi=4): {luas_persegi(4)}")

# Latihan 2: Buat function untuk menghitung faktorial
# TODO: Buat function faktorial(n) yang return n!
def faktorial(n):
    if n <= 1:
        return 1
    hasil = 1
    for i in range(2, n + 1):
        hasil *= i
    return hasil

print(f"Faktorial 5: {faktorial(5)}")

# ------------------------------------------------------------------
# Bagian 2: Function dengan Multiple Return
# ------------------------------------------------------------------
print("\n--- Bagian 2: Function dengan Multiple Return ---")

# Contoh
def hitung(a, b):
    return a + b, a - b, a * b, a / b

tambah, kurang, kali, bagi = hitung(10, 3)
print(f"10 + 3 = {tambah}")
print(f"10 - 3 = {kurang}")
print(f"10 * 3 = {kali}")
print(f"10 / 3 = {bagi:.2f}")

# Latihan 3: Function keliling dan luas lingkaran
# TODO: Buat function lingkaran(jari_jari) yang return (luas, keliling)
# Luas = pi * r^2, Keliling = 2 * pi * r
import math

def lingkaran(r):
    luas = math.pi * r ** 2
    keliling = 2 * math.pi * r
    return luas, keliling

luas_l, keliling_l = lingkaran(7)
print(f"\nLingkaran (r=7):")
print(f"  Luas: {luas_l:.2f}")
print(f"  Keliling: {keliling_l:.2f}")

# ------------------------------------------------------------------
# Bagian 3: Default Parameter
# ------------------------------------------------------------------
print("\n--- Bagian 3: Default Parameter ---")

# Contoh
def sapa_lengkap(nama, pesan="Halo", tanda="!"):
    return f"{pesan}, {nama}{tanda}"

print(sapa_lengkap("Budi"))
print(sapa_lengkap("Siti", "Selamat pagi", "!!!"))

# Latihan 4: Function dengan default parameter
# TODO: Buat function hitung_bmi(berat, tinggi, satuan="metric")
# Jika satuan="imperial", konversi dulu ke metric
def hitung_bmi(berat, tinggi_cm, satuan="metric"):
    if satuan == "imperial":
        berat = berat * 0.453592
        tinggi_cm = tinggi_cm * 2.54
    tinggi_m = tinggi_cm / 100
    return berat / (tinggi_m ** 2)

print(f"\nBMI (metric): {hitung_bmi(70, 175):.2f}")
print(f"BMI (imperial): {hitung_bmi(154, 69, 'imperial'):.2f}")

# ------------------------------------------------------------------
# Bagian 4: *args dan **kwargs
# ------------------------------------------------------------------
print("\n--- Bagian 4: *args dan **kwargs ---")

# Contoh *args
def jumlahkan_semua(*angka):
    return sum(angka)

print(f"Jumlah 1,2,3,4,5: {jumlahkan_semua(1, 2, 3, 4, 5)}")

# Contoh **kwargs
def print_info(**info):
    for key, value in info.items():
        print(f"  {key}: {value}")

print("\nInfo mahasiswa:")
print_info(nama="Andi", umur=20, jurusan="Informatika")

# Latihan 5: Function yang menerima berbagai argumen
# TODO: Buat function rata_rata(*nilai) yang return rata-rata
def rata_rata(*nilai):
    if len(nilai) == 0:
        return 0
    return sum(nilai) / len(nilai)

print(f"\nRata-rata 80, 90, 70, 85: {rata_rata(80, 90, 70, 85)}")

# ------------------------------------------------------------------
# Bagian 5: Variable Scope
# ------------------------------------------------------------------
print("\n--- Bagian 5: Variable Scope ---")

x = 10  # Global

def scope_demo():
    global x
    x = 20
    y = 5  # Local
    print(f"  Di dalam fungsi: x = {x}, y = {y}")

scope_demo()
print(f"Di luar fungsi: x = {x}")
# print(y)  # Error: y tidak terdefinisi di sini

# ------------------------------------------------------------------
# Bagian 6: Lambda Expression
# ------------------------------------------------------------------
print("\n--- Bagian 6: Lambda Expression ---")

# Contoh
kali = lambda a, b: a * b
print(f"Lambda 3 * 4: {kali(3, 4)}")

kuadrat = lambda x: x ** 2
print(f"Lambda 5^2: {kuadrat(5)}")

# Latihan 6: Lambda untuk mengurutkan
# TODO: Buat list tuple [(nama, umur)], urutkan berdasarkan umur
data = [("Andi", 25), ("Budi", 30), ("Citra", 22)]
urut_umur = sorted(data, key=lambda x: x[1])
print(f"\nData diurutkan berdasarkan umur: {urut_umur}")

# ------------------------------------------------------------------
# Bagian 7: Higher-Order Functions (map, filter, reduce)
# ------------------------------------------------------------------
print("\n--- Bagian 7: Higher-Order Functions ---")

angka = [1, 2, 3, 4, 5]

# Map: ubah setiap elemen
kuadrat_list = list(map(lambda x: x ** 2, angka))
print(f"Map kuadrat: {kuadrat_list}")

# Filter: seleksi elemen
genap_list = list(filter(lambda x: x % 2 == 0, angka))
print(f"Filter genap: {genap_list}")

# Reduce: gabungkan elemen
from functools import reduce
jumlah = reduce(lambda a, b: a + b, angka)
print(f"Reduce jumlah: {jumlah}")

# ------------------------------------------------------------------
# Bagian 8: Latihan Mandiri - Kalkulator
# ------------------------------------------------------------------
print("\n--- Bagian 8: Latihan Mandiri - Kalkulator ---")
print("Buat kalkulator sederhana menggunakan function")

def kalkulator(a, b, operasi):
    if operasi == "tambah":
        return a + b
    elif operasi == "kurang":
        return a - b
    elif operasi == "kali":
        return a * b
    elif operasi == "bagi":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Operasi tidak dikenali"

# Test kalkulator
test_cases = [
    (10, 5, "tambah"),
    (10, 5, "kurang"),
    (10, 5, "kali"),
    (10, 5, "bagi"),
    (10, 0, "bagi"),
]

for a, b, op in test_cases:
    print(f"  {a} {op} {b} = {kalkulator(a, b, op)}")

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
