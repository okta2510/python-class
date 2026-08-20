#!/usr/bin/env python3
"""
Sesi 07: Latihan Error Handling
"""

print("=" * 50)
print("LATIHAN SESI 07 - ERROR HANDLING")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: Jenis-Jenis Error
# ------------------------------------------------------------------
print("\n--- Bagian 1: Jenis-Jenis Error ---")

# Contoh error yang umum

# 1. ZeroDivisionError
try:
    hasil = 10 / 0
except ZeroDivisionError:
    print("Error: Tidak bisa membagi dengan nol!")

# 2. ValueError
try:
    angka = int("abc")
except ValueError:
    print("Error: Input bukan angka yang valid!")

# 3. TypeError
try:
    hasil = "10" + 5
except TypeError:
    print("Error: Tidak bisa menggabungkan string dan integer!")

# 4. IndexError
try:
    list_data = [1, 2, 3]
    print(list_data[5])
except IndexError:
    print("Error: Index di luar range!")

# 5. KeyError
try:
    dict_data = {"nama": "Andi"}
    print(dict_data["alamat"])
except KeyError:
    print("Error: Key tidak ditemukan!")

# 6. FileNotFoundError
try:
    with open("file_tidak_ada.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Error: File tidak ditemukan!")

# ------------------------------------------------------------------
# Bagian 2: Try-Except Dasar
# ------------------------------------------------------------------
print("\n--- Bagian 2: Try-Except Dasar ---")

def bagi(a, b):
    try:
        hasil = a / b
        return hasil
    except ZeroDivisionError:
        return "Error: Tidak bisa membagi dengan nol!"

print(f"10 / 2 = {bagi(10, 2)}")
print(f"10 / 0 = {bagi(10, 0)}")

# Latihan 1: Safe input
# TODO: Buat function safe_input() yang menerima prompt
# Return integer jika valid, else return None
def safe_input(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return None

# Test (akan meminta input, kita simulasi)
print(f"\nSimulasi safe_input: {safe_input('Masukkan angka: ') if False else 'Lihat kode'}")

# ------------------------------------------------------------------
# Bagian 3: Multiple Except dan Else
# ------------------------------------------------------------------
print("\n--- Bagian 3: Multiple Except dan Else ---")

def hitung_pembagian(a, b):
    try:
        hasil = a / b
    except ZeroDivisionError:
        return "Error: Pembagian dengan nol!"
    except TypeError:
        return "Error: Input harus angka!"
    else:
        return f"Hasil: {hasil:.2f}"

print(hitung_pembagian(10, 2))
print(hitung_pembagian(10, 0))
print(hitung_pembagian("10", 2))

# ------------------------------------------------------------------
# Bagian 4: Finally
# ------------------------------------------------------------------
print("\n--- Bagian 4: Finally ---")

def baca_file_safe(nama_file):
    f = None
    try:
        f = open(nama_file, "r")
        return f.read()
    except FileNotFoundError:
        return "Error: File tidak ditemukan!"
    finally:
        if f:
            f.close()
            print("File ditutup (finally)")

print(baca_file_safe("file_tidak_ada.txt"))

# ------------------------------------------------------------------
# Bagian 5: Custom Exception
# ------------------------------------------------------------------
print("\n--- Bagian 5: Custom Exception ---")

class UsiaError(Exception):
    def __init__(self, pesan):
        self.pesan = pesan
        super().__init__(self.pesan)

def set_usia(usia):
    if usia < 0:
        raise UsiaError("Usia tidak boleh negatif!")
    if usia > 150:
        raise UsiaError("Usia terlalu besar!")
    return f"Usia: {usia} tahun"

print(set_usia(25))

try:
    print(set_usia(-5))
except UsiaError as e:
    print(f"Error: {e.pesan}")

try:
    print(set_usia(200))
except UsiaError as e:
    print(f"Error: {e.pesan}")

# ------------------------------------------------------------------
# Bagian 6: Nested Try-Except
# ------------------------------------------------------------------
print("\n--- Bagian 6: Nested Try-Except ---")

def proses_data(data):
    try:
        try:
            nilai = int(data)
        except ValueError:
            return "Error: Data bukan angka!"
        hasil = 100 / nilai
        return f"Hasil: {hasil:.2f}"
    except ZeroDivisionError:
        return "Error: Nilai tidak boleh nol!"

print(proses_data("abc"))
print(proses_data("0"))
print(proses_data("5"))

# ------------------------------------------------------------------
# Bagian 7: Assertion
# ------------------------------------------------------------------
print("\n--- Bagian 7: Assertion ---")

def set_nilai(nilai):
    assert 0 <= nilai <= 100, "Nilai harus antara 0-100"
    return f"Nilai: {nilai}"

print(set_nilai(85))

try:
    print(set_nilai(150))
except AssertionError as e:
    print(f"Assertion Error: {e}")

# ------------------------------------------------------------------
# Bagian 8: Latihan Mandiri - Kalkulator Safe
# ------------------------------------------------------------------
print("\n--- Bagian 8: Latihan Mandiri - Kalkulator Safe ---")
print("Buat kalkulator dengan error handling lengkap")

def kalkulator_safe(a, b, operasi):
    try:
        a = float(a)
        b = float(b)
    except (ValueError, TypeError):
        return "Error: Input harus berupa angka!"
    
    try:
        if operasi == "tambah":
            return a + b
        elif operasi == "kurang":
            return a - b
        elif operasi == "kali":
            return a * b
        elif operasi == "bagi":
            if b == 0:
                raise ZeroDivisionError
            return a / b
        else:
            return "Error: Operasi tidak dikenali"
    except ZeroDivisionError:
        return "Error: Tidak bisa membagi dengan nol!"

test_cases = [
    (10, 5, "tambah"),
    ("abc", 5, "tambah"),
    (10, 0, "bagi"),
    (10, 5, "bagi"),
]

for a, b, op in test_cases:
    print(f"  Kalkulator({a}, {b}, '{op}'): {kalkulator_safe(a, b, op)}")

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
