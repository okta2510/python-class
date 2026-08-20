#!/usr/bin/env python3
"""
Sesi 09: Latihan Tabulate
"""

print("=" * 50)
print("LATIHAN SESI 09 - TABULATE")
print("=" * 50)

# Pastikan tabulate sudah diinstall
try:
    from tabulate import tabulate
except ImportError:
    print("ERROR: Library 'tabulate' belum terinstall!")
    print("Install dengan: pip install tabulate")
    exit(1)

# ------------------------------------------------------------------
# Bagian 1: Basic Table dari List
# ------------------------------------------------------------------
print("\n--- Bagian 1: Basic Table dari List ---")

# Contoh
data = [
    ["Andi", 20, "Informatika", 3.5],
    ["Budi", 22, "Sistem Informasi", 3.8],
    ["Citra", 21, "Informatika", 3.2],
]

headers = ["Nama", "Umur", "Jurusan", "IPK"]

print(tabulate(data, headers=headers, tablefmt="grid"))

# Latihan 1: Buat tabel nilai siswa
# TODO: Buat list dengan data [Nama, Algoritma, Basis Data, Web]
# Tampilkan dengan tabulate format grid
nilai_siswa = [
    ["Andi", 85, 90, 78],
    ["Budi", 75, 88, 92],
    ["Citra", 90, 85, 88],
    ["Dewi", 82, 79, 85]
]

print(f"\n--- Tabel Nilai Siswa ---")
print(tabulate(nilai_siswa, headers=["Nama", "Algoritma", "Basis Data", "Web"], tablefmt="grid"))

# ------------------------------------------------------------------
# Bagian 2: Table dengan Tampilan Berbeda
# ------------------------------------------------------------------
print("\n--- Bagian 2: Format Tabel Berbeda ---")

data_simple = [
    ["Andi", 20, "Informatika"],
    ["Budi", 22, "Sistem Informasi"],
]

# Grid
print("Grid format:")
print(tabulate(data_simple, headers=["Nama", "Umur", "Jurusan"], tablefmt="grid"))

# Pipe (Markdown)
print("\nPipe format (Markdown):")
print(tabulate(data_simple, headers=["Nama", "Umur", "Jurusan"], tablefmt="pipe"))

# Fancy Grid
print("\nFancy Grid format:")
print(tabulate(data_simple, headers=["Nama", "Umur", "Jurusan"], tablefmt="fancy_grid"))

# ------------------------------------------------------------------
# Bagian 3: Table dari Dictionary
# ------------------------------------------------------------------
print("\n--- Bagian 3: Table dari Dictionary ---")

# Contoh
data_dict = [
    {"Nama": "Andi", "Umur": 20, "Jurusan": "Informatika"},
    {"Nama": "Budi", "Umur": 22, "Jurusan": "Sistem Informasi"},
    {"Nama": "Citra", "Umur": 21, "Jurusan": "Informatika"},
]

print(tabulate(data_dict, headers="keys", tablefmt="grid"))

# Latihan 2: Dictionary produk
# TODO: Buat list of dict dengan produk (nama, harga, stok, kategori)
# Tampilkan dengan tabulate
produk = [
    {"nama": "Laptop", "harga": 8500000, "stok": 5, "kategori": "Elektronik"},
    {"nama": "Mouse", "harga": 150000, "stok": 20, "kategori": "Aksesoris"},
    {"nama": "Keyboard", "harga": 350000, "stok": 15, "kategori": "Aksesoris"},
]

print(f"\n--- Daftar Produk ---")
print(tabulate(produk, headers="keys", tablefmt="fancy_grid"))

# ------------------------------------------------------------------
# Bagian 4: Custom Formatting
# ------------------------------------------------------------------
print("\n--- Bagian 4: Custom Formatting ---")

data_angka = [
    [1, 1000, 85.5],
    [2, 2500, 92.3],
    [3, 500, 78.9],
]

# Float formatting dengan str.format
formatted_data = [
    [row[0], f"Rp{row[1]:,}", f"{row[2]:.1f}%"]
    for row in data_angka
]

print(tabulate(formatted_data, headers=["No", "Harga", "Nilai"], tablefmt="grid"))

# ------------------------------------------------------------------
# Bagian 5: Menghitung Total dengan NumPy-style
# ------------------------------------------------------------------
print("\n--- Bagian 5: Tabel dengan Total ---")

nilai = [
    ["Andi", 85, 90, 78],
    ["Budi", 75, 88, 92],
    ["Citra", 90, 85, 88],
]

# Hitung total per siswa
hasil = []
for row in nilai:
    nama = row[0]
    nilai_list = row[1:]
    rata = sum(nilai_list) / len(nilai_list)
    total = sum(nilai_list)
    hasil.append([nama] + nilai_list + [total, f"{rata:.1f}"])

print(tabulate(hasil, headers=["Nama", "Algo", "BD", "Web", "Total", "Rata"], tablefmt="grid"))

# ------------------------------------------------------------------
# Bagian 6: Sorting Data
# ------------------------------------------------------------------
print("\n--- Bagian 6: Sorting Data ---")

mahasiswa = [
    {"nama": "Citra", "nilai": 88, "umur": 21},
    {"nama": "Andi", "nilai": 85, "umur": 20},
    {"nama": "Budi", "nilai": 92, "umur": 22},
]

# Sort by nilai descending
urut_nilai = sorted(mahasiswa, key=lambda x: x["nilai"], reverse=True)
print("Diurutkan berdasarkan nilai (descending):")
print(tabulate(urut_nilai, headers="keys", tablefmt="grid"))

# ------------------------------------------------------------------
# Bagian 7: Latihan Mandiri - Laporan Nilai
# ------------------------------------------------------------------
print("\n--- Bagian 7: Latihan Mandiri - Laporan Nilai ---")
print("Buat laporan nilai kelas dengan tabulate")

# TODO: Buat data nilai kelas, tampilkan tabel dengan grade
# Tambahkan kolom Grade (A: >=90, B: >=80, C: >=70, D: >=60, E: <60)

nilai_kelas = [
    {"nama": "Andi", "alpro": 92, "web": 85, "basis_data": 78},
    {"nama": "Budi", "alpro": 85, "web": 90, "basis_data": 88},
    {"nama": "Citra", "alpro": 78, "web": 82, "basis_data": 75},
    {"nama": "Dewi", "alpro": 95, "web": 88, "basis_data": 92},
]

def tentukan_grade(nilai_list):
    rata = sum(nilai_list) / len(nilai_list)
    if rata >= 90:
        return "A"
    elif rata >= 80:
        return "B"
    elif rata >= 70:
        return "C"
    elif rata >= 60:
        return "D"
    else:
        return "E"

laporan = []
for mhs in nilai_kelas:
    nama = mhs["nama"]
    nilai_list = [mhs["alpro"], mhs["web"], mhs["basis_data"]]
    rata = sum(nilai_list) / len(nilai_list)
    grade = tentukan_grade(nilai_list)
    laporan.append([nama] + nilai_list + [f"{rata:.1f}", grade])

print("\nLaporan Nilai Kelas:")
print(tabulate(laporan, headers=["Nama", "Alpro", "Web", "Basis Data", "Rata", "Grade"], tablefmt="fancy_grid"))

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
