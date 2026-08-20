#!/usr/bin/env python3
"""
Sesi 06: Latihan Module, JSON, Regex, PIP
"""

print("=" * 50)
print("LATIHAN SESI 06 - MODULE, JSON, REGEX, PIP")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: Import Module
# ------------------------------------------------------------------
print("\n--- Bagian 1: Import Module ---")

# Contoh: Import module built-in
import math
import random
from datetime import datetime, timedelta
from os import path

print(f"Nilai pi: {math.pi}")
print(f"Akar 16: {math.sqrt(16)}")
print(f"Angka random: {random.randint(1, 100)}")
print(f"Sekarang: {datetime.now()}")

# Latihan 1: Gunakan module datetime
# TODO: Hitung umur dari tanggal lahir (tahun 2000, bulan 5, hari 15)
lahir = datetime(2000, 5, 15)
sekarang = datetime.now()
umur = sekarang - lahir
print(f"\nUmur: {umur.days // 365} tahun ({umur.days} hari)")

# Latihan 2: Gunakan module random
# TODO: Buat simulasi lempar dadu 10 kali, hitung frekuensi tiap angka
print(f"\nSimulasi lempar dadu 10 kali:")
hasil_dadu = [random.randint(1, 6) for _ in range(10)]
frekuensi = {}
for angka in hasil_dadu:
    frekuensi[angka] = frekuensi.get(angka, 0) + 1

for angka in sorted(frekuensi.keys()):
    print(f"  Angka {angka}: {frekuensi[angka]} kali")

# ------------------------------------------------------------------
# Bagian 2: Membuat Module Sendiri
# ------------------------------------------------------------------
print("\n--- Bagian 2: Module Sendiri ---")

# Contoh: Simulasi import module custom
# Simpan kode berikut ke file helper.py untuk di-import

# helper.py
# def sapa(nama):
#     return f"Halo, {nama}!"
#
# def tambah(a, b):
#     return a + b

# Di sini kita simulasi dengan mendefinisikan fungsi langsung
def sapa(nama):
    return f"Halo, {nama}!"

def tambah(a, b):
    return a + b

print(f"Module helper: {sapa('Andi')}")
print(f"Module helper: 3 + 5 = {tambah(3, 5)}")

# ------------------------------------------------------------------
# Bagian 3: JSON
# ------------------------------------------------------------------
print("\n--- Bagian 3: JSON ---")

import json

# Dict ke JSON string
data = {
    "nama": "Budi",
    "umur": 25,
    "jurusan": "Informatika",
    "nilai": [85, 90, 78]
}

json_str = json.dumps(data, indent=2)
print(f"JSON string:\n{json_str}")

# JSON string ke Dict
json_input = '{"nama": "Siti", "umur": 22}'
data_dict = json.loads(json_input)
print(f"\nDari JSON: {data_dict['nama']}")

# Latihan 3: Simpan dan baca JSON file
# TODO: Buat dictionary mahasiswa, simpan ke file JSON, baca kembali
import os

mahasiswa = {
    "nama": "Andi",
    "npm": "2024001",
    "jurusan": "Informatika",
    "nilai": {"alpro": 85, "web": 90, "basis_data": 78}
}

# Simpan ke file
with open("temp_mahasiswa.json", "w") as f:
    json.dump(mahasiswa, f, indent=2)
print(f"\nData tersimpan ke temp_mahasiswa.json")

# Baca dari file
with open("temp_mahasiswa.json", "r") as f:
    data_baca = json.load(f)
print(f"Data dibaca: {data_baca['nama']}")
print(f"Nilai alpro: {data_baca['nilai']['alpro']}")

# ------------------------------------------------------------------
# Bagian 4: Regular Expression (Regex)
# ------------------------------------------------------------------
print("\n--- Bagian 4: Regular Expression ---")

import re

# Contoh
text = "Email saya adalah andi@example.com dan budi@test.org"
emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)
print(f"Email ditemukan: {emails}")

# Validasi email
email = "test@example.com"
valid = re.match(r'[\w\.-]+@[\w\.-]+\.\w+', email)
print(f"Email valid: {bool(valid)}")

# Validasi nomor telepon
phone = "081234567890"
valid_phone = re.match(r'^08\d{8,11}$', phone)
print(f"Nomor telepon valid: {bool(valid_phone)}")

# Latihan 4: Validasi data
# TODO: Buat fungsi untuk validasi NPM (format: 20XXXXXXX, 10 digit angka)
def validasi_npm(npm):
    pattern = r'^\d{10}$'
    return bool(re.match(pattern, str(npm)))

print(f"\nValidasi NPM:")
print(f"  2024001001: {validasi_npm('2024001001')}")
print(f"  2024001: {validasi_npm('2024001')}")
print(f"  ABC123: {validasi_npm('ABC123')}")

# ------------------------------------------------------------------
# Bagian 5: PIP
# ------------------------------------------------------------------
print("\n--- Bagian 5: PIP ---")

# Cek PIP version
import subprocess
result = subprocess.run(["pip", "--version"], capture_output=True, text=True)
print(f"PIP version: {result.stdout.strip()}")

# List installed packages
result = subprocess.run(["pip", "list"], capture_output=True, text=True)
print(f"\n5 package pertama yang terinstall:")
packages = result.stdout.strip().split("\n")
for pkg in packages[2:7]:
    print(f"  {pkg}")

# ------------------------------------------------------------------
# Bagian 6: Latihan Mandiri - API Simulator
# ------------------------------------------------------------------
print("\n--- Bagian 6: Latihan Mandiri - API Simulator ---")
print("Simulasi response API menggunakan JSON")

# TODO: Buat fungsi yang menerima response JSON string
# Parse dan ekstrak data pengguna (nama, email, status)

response_json = '''
{
    "status": "success",
    "data": {
        "id": 1,
        "nama": "Andi",
        "email": "andi@example.com",
        "aktif": true
    }
}
'''

parsed = json.loads(response_json)
status = parsed["status"]
data = parsed["data"]
nama = data["nama"]
email = data["email"]
aktif = data["aktif"]

print(f"\nResponse API:")
print(f"  Status: {status}")
print(f"  Nama: {nama}")
print(f"  Email: {email}")
print(f"  Aktif: {aktif}")

# Hapus file temporary
if os.path.exists("temp_mahasiswa.json"):
    os.remove("temp_mahasiswa.json")

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
