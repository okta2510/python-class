#!/usr/bin/env python3
"""
Sesi 02: Latihan List, Tuple, Set, Dictionary
"""

print("=" * 50)
print("LATIHAN SESI 02 - LIST, TUPLE, SET, DICTIONARY")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: List
# ------------------------------------------------------------------
print("\n--- Bagian 1: List ---")

buah = ["apel", "jeruk", "mangga", "pisang"]
print(f"Buah awal: {buah}")
print(f"Jumlah buah: {len(buah)}")
print(f"Buah pertama: {buah[0]}")
print(f"Buah terakhir: {buah[-1]}")
print(f"Buah index 1-2: {buah[1:3]}")

# Contoh operasi list
buah.append("anggur")
print(f"Setelah append: {buah}")

buah.insert(1, "stroberi")
print(f"Setelah insert: {buah}")

buah.remove("jeruk")
print(f"Setelah remove: {buah}")

buah.pop()
print(f"Setelah pop(): {buah}")

# Latihan 1: Manipulasi list
# TODO: Buat list nilai dengan [85, 90, 78, 92, 88]
# Tambahkan nilai 95, ubah nilai index 2 menjadi 80, urutkan list
nilai = [85, 90, 78, 92, 88]
nilai.append(95)
nilai[2] = 80
nilai.sort()
print(f"\nNilai setelah manipulasi: {nilai}")
print(f"Nilai tertinggi: {max(nilai)}")
print(f"Nilai terendah: {min(nilai)}")
print(f"Rata-rata: {sum(nilai) / len(nilai)}")

# Latihan 2: Filter list
# TODO: Dari list buah, buat list baru yang hanya berisi buah dengan lebih dari 5 huruf
buah_lain = ["apel", "jeruk", "mangga", "pisang", "strawberry", "nanas", "semangka"]
buah_panjang = [b for b in buah_lain if len(b) > 5]
print(f"\nBuah dengan >5 huruf: {buah_panjang}")

# ------------------------------------------------------------------
# Bagian 2: Tuple
# ------------------------------------------------------------------
print("\n--- Bagian 2: Tuple ---")

# Contoh tuple
warna = ("merah", "hijau", "biru")
print(f"Warna: {warna}")
print(f"Warna pertama: {warna[0]}")

# Unpacking
r, g, b = warna
print(f"R: {r}, G: {g}, B: {b}")

# Latihan 3: Tuple koordinat
# TODO: Buat tuple koordinat (x, y) = (10, 20)
# Tampilkan x dan y, lalu hitung jarak dari origin (0,0)
koordinat = (10, 20)
x, y = koordinat
jarak = (x ** 2 + y ** 2) ** 0.5
print(f"\nKoordinat: {koordinat}")
print(f"Jarak dari origin: {jarak:.2f}")

# ------------------------------------------------------------------
# Bagian 3: Set
# ------------------------------------------------------------------
print("\n--- Bagian 3: Set ---")

# Contoh set
angka_set = {1, 2, 3, 2, 4, 3}
print(f"Set angka: {angka_set}")  # Duplikat otomatis dihilangkan

angka_set.add(5)
angka_set.update([6, 7])
print(f"Setelah add/update: {angka_set}")

angka_set.remove(3)
print(f"Setelah remove 3: {angka_set}")

# Latihan 4: Operasi himpunan
# TODO: Buat setA = {1, 2, 3, 4, 5} dan setB = {4, 5, 6, 7, 8}
# Tampilkan union, intersection, dan difference
setA = {1, 2, 3, 4, 5}
setB = {4, 5, 6, 7, 8}

print(f"\nSet A: {setA}")
print(f"Set B: {setB}")
print(f"Union: {setA | setB}")
print(f"Intersection: {setA & setB}")
print(f"Difference (A - B): {setA - setB}")

# ------------------------------------------------------------------
# Bagian 4: Dictionary
# ------------------------------------------------------------------
print("\n--- Bagian 4: Dictionary ---")

# Contoh dictionary
mahasiswa = {
    "nama": "Budi",
    "umur": 20,
    "jurusan": "Informatika",
    "ipk": 3.5
}

print(f"Mahasiswa: {mahasiswa}")
print(f"Nama: {mahasiswa['nama']}")
print(f"Nama (get): {mahasiswa.get('nama')}")
print(f"Kelas: {mahasiswa.get('kelas', 'Tidak ada')}")

# Iterasi dictionary
for key, value in mahasiswa.items():
    print(f"  {key}: {value}")

# Latihan 5: Manipulasi dictionary
# TODO: Tambahkan key "alamat" dengan value "Jakarta"
# Ubah "ipk" menjadi 3.8, hapus "jurusan"
mahasiswa["alamat"] = "Jakarta"
mahasiswa["ipk"] = 3.8
del mahasiswa["jurusan"]

print(f"\nMahasiswa setelah manipulasi: {mahasiswa}")

# Latihan 6: Dictionary nested
# TODO: Buat dictionary kelas dengan 3 siswa, masing-masing punya nama dan nilai
kelas = {
    "siswa1": {"nama": "Andi", "nilai": 85},
    "siswa2": {"nama": "Budi", "nilai": 90},
    "siswa3": {"nama": "Citra", "nilai": 78}
}

print(f"\nData Kelas:")
for siswa, data in kelas.items():
    print(f"  {siswa}: {data['nama']} - {data['nilai']}")

# ------------------------------------------------------------------
# Bagian 5: Latihan Mandiri - Inventory
# ------------------------------------------------------------------
print("\n--- Bagian 5: Latihan Mandiri - Inventory ---")
print("Buat sistem inventory sederhana menggunakan dictionary")

# TODO: Buat dictionary inventory dengan minimal 3 barang
# Setiap barang punya nama, harga, stok
# Hitung total nilai inventory (harga * stok untuk semua barang)

inventory = {
    "brg001": {"nama": "Laptop", "harga": 8500000, "stok": 5},
    "brg002": {"nama": "Mouse", "harga": 150000, "stok": 20},
    "brg003": {"nama": "Keyboard", "harga": 350000, "stok": 15}
}

print("\nInventory:")
total_nilai = 0
for kode, barang in inventory.items():
    nilai = barang["harga"] * barang["stok"]
    total_nilai += nilai
    print(f"  {kode}: {barang['nama']} - Rp{barang['harga']:,} x {barang['stok']} = Rp{nilai:,}")

print(f"\nTotal Nilai Inventory: Rp{total_nilai:,}")

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
