#!/usr/bin/env python3
"""
Sesi 08: Latihan Input & Output
"""

print("=" * 50)
print("LATIHAN SESI 08 - INPUT & OUTPUT")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: Input Dasar
# ------------------------------------------------------------------
print("\n--- Bagian 1: Input Dasar ---")

# Contoh
# nama = input("Masukkan nama: ")
# print(f"Halo, {nama}!")

# Simulasi input dengan variable
nama_simulasi = "Andi"
umur_simulasi = 20
print(f"Simulasi input: Halo, {nama_simulasi}! Umur {umur_simulasi} tahun")

# Latihan 1: Kumpulkan data user
# TODO: Buat program yang minta input nama, kota, tahun lahir
# Hitung umur dan tampilkan formatted output
print("\n--- Program Data Diri ---")
nama = "Budi"
kota = "Jakarta"
tahun_lahir = 1995
umur = 2024 - tahun_lahir

print(f"Nama: {nama}")
print(f"Kota: {kota}")
print(f"Tahun Lahir: {tahun_lahir}")
print(f"Umur: {umur} tahun")
print(f"Halo, saya {nama} dari {kota}, umur {umur} tahun.")

# ------------------------------------------------------------------
# Bagian 2: Format String
# ------------------------------------------------------------------
print("\n--- Bagian 2: Format String ---")

# f-string (Python 3.6+)
nama = "Citra"
nilai = 85.5
print(f"Nama: {nama:10} | Nilai: {nilai:6.2f}")

# .format()
print("Nama: {} | Nilai: {:.2f}".format(nama, nilai))

# % formatting
print("Nama: %s | Nilai: %.2f" % (nama, nilai))

# Latihan 2: Format output tabel sederhana
# TODO: Tampilkan data mahasiswa dalam format tabel
print("\n--- Tabel Mahasiswa ---")
print(f"{'NPM':<12} {'Nama':<15} {'Nilai':>6}")
print("-" * 35)
print(f"{'2024001':<12} {'Andi':<15} {85:>6}")
print(f"{'2024002':<12} {'Budi':<15} {90:>6}")
print(f"{'2024003':<12} {'Citra':<15} {78:>6}")

# ------------------------------------------------------------------
# Bagian 3: Menulis File (Write)
# ------------------------------------------------------------------
print("\n--- Bagian 3: Menulis File ---")

# Contoh: Menulis file
with open("latihan_output.txt", "w") as f:
    f.write("Hello World\n")
    f.write("Ini baris kedua\n")

print("File 'latihan_output.txt' berhasil ditulis.")

# Latihan 3: Simpan data ke file
# TODO: Simpan list data mahasiswa ke file teks
mahasiswa_list = [
    {"nama": "Andi", "nilai": 85},
    {"nama": "Budi", "nilai": 90},
    {"nama": "Citra", "nilai": 78}
]

with open("data_mahasiswa.txt", "w") as f:
    for mhs in mahasiswa_list:
        f.write(f"{mhs['nama']},{mhs['nilai']}\n")

print("File 'data_mahasiswa.txt' berhasil ditulis.")

# ------------------------------------------------------------------
# Bagian 4: Membaca File (Read)
# ------------------------------------------------------------------
print("\n--- Bagian 4: Membaca File ---")

# Baca file yang tadi ditulis
with open("data_mahasiswa.txt", "r") as f:
    lines = f.readlines()

print(f"Jumlah baris: {len(lines)}")
for line in lines:
    nama, nilai = line.strip().split(",")
    print(f"  {nama}: {nilai}")

# Latihan 4: Baca dan proses file
# TODO: Baca file, hitung rata-rata nilai
with open("data_mahasiswa.txt", "r") as f:
    lines = f.readlines()

nilai_list = []
for line in lines:
    _, nilai = line.strip().split(",")
    nilai_list.append(int(nilai))

rata_rata = sum(nilai_list) / len(nilai_list)
print(f"\nRata-rata nilai: {rata_rata:.2f}")

# ------------------------------------------------------------------
# Bagian 5: Append ke File
# ------------------------------------------------------------------
print("\n--- Bagian 5: Append ke File ---")

# Tambah data baru ke file
with open("data_mahasiswa.txt", "a") as f:
    f.write("Dewi,92\n")

print("Data baru ditambahkan ke 'data_mahasiswa.txt'")

# Baca kembali untuk verifikasi
with open("data_mahasiswa.txt", "r") as f:
    content = f.read()
print(f"\nIsi file sekarang:\n{content}")

# ------------------------------------------------------------------
# Bagian 6: Context Manager
# ------------------------------------------------------------------
print("\n--- Bagian 6: Context Manager ---")

# With statement secara otomatis menutup file
with open("data_mahasiswa.txt", "r") as f:
    first_line = f.readline()
print(f"Baris pertama: {first_line.strip()}")

# ------------------------------------------------------------------
# Bagian 7: JSON Output
# ------------------------------------------------------------------
print("\n--- Bagian 7: JSON Output ---")

import json

data = {
    "nama": "Eko",
    "umur": 28,
    "hobi": ["membaca", "coding", "musik"]
}

with open("data_user.json", "w") as f:
    json.dump(data, f, indent=2)

print("File 'data_user.json' berhasil ditulis.")

with open("data_user.json", "r") as f:
    data_baca = json.load(f)
print(f"Nama dari JSON: {data_baca['nama']}")
print(f"Umur dari JSON: {data_baca['umur']}")

# ------------------------------------------------------------------
# Bagian 8: Latihan Mandiri - Logger
# ------------------------------------------------------------------
print("\n--- Bagian 8: Latihan Mandiri - Logger ---")
print("Buat logger sederhana yang mencatat aktivitas ke file")

from datetime import datetime

def log_aktivitas(aktivitas):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    pesan = f"[{timestamp}] {aktivitas}"
    with open("log.txt", "a") as f:
        f.write(pesan + "\n")
    return pesan

# Test logger
log_aktivitas("Program dimulai")
log_aktivitas("User login")
log_aktivitas("Data dimuat")
log_aktivitas("Program selesai")

print("Log berhasil ditulis ke 'log.txt'")
print("\nIsi log:")
with open("log.txt", "r") as f:
    print(f.read())

# Bersihkan file temporary
import os
for temp_file in ["latihan_output.txt", "data_mahasiswa.txt", "data_user.json", "log.txt"]:
    if os.path.exists(temp_file):
        os.remove(temp_file)
        print(f"File '{temp_file}' dihapus.")

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
