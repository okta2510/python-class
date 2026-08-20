#!/usr/bin/env python3
"""
Sesi 05: Latihan Object Oriented Programming (OOP)
"""

print("=" * 50)
print("LATIHAN SESI 05 - OBJECT ORIENTED PROGRAMMING")
print("=" * 50)

# ------------------------------------------------------------------
# Bagian 1: Class dan Object Dasar
# ------------------------------------------------------------------
print("\n--- Bagian 1: Class dan Object Dasar ---")

# Contoh
class Mahasiswa:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur
    
    def sapa(self):
        return f"Halo, saya {self.nama}, umur {self.umur} tahun"

andi = Mahasiswa("Andi", 20)
print(andi.sapa())
print(f"Nama: {andi.nama}")
print(f"Umur: {andi.umur}")

# Latihan 1: Buat class "Buku"
# TODO: Buat class Buku dengan attribute judul, penulis, tahun
# Buat method info() yang return string info buku
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
    
    def info(self):
        return f"{self.judul} oleh {self.penulis} ({self.tahun})"

buku1 = Buku("Laskar Pelangi", "Andrea Hirata", 2005)
print(f"\n{buku1.info()}")

# ------------------------------------------------------------------
# Bagian 2: Class dengan Method
# ------------------------------------------------------------------
print("\n--- Bagian 2: Class dengan Method ---")

# Contoh
class RekeningBank:
    def __init__(self, pemilik, saldo_awal=0):
        self.pemilik = pemilik
        self.saldo = saldo_awal
    
    def deposit(self, jumlah):
        self.saldo += jumlah
        return f"Deposit Rp{jumlah:,}. Saldo: Rp{self.saldo:,}"
    
    def withdraw(self, jumlah):
        if jumlah > self.saldo:
            return "Saldo tidak mencukupi"
        self.saldo -= jumlah
        return f"Withdraw Rp{jumlah:,}. Saldo: Rp{self.saldo:,}"
    
    def get_saldo(self):
        return self.saldo

rekening = RekeningBank("Andi", 1000000)
print(rekening.deposit(500000))
print(rekening.withdraw(200000))
print(rekening.withdraw(2000000))
print(f"Saldo akhir: Rp{rekening.get_saldo():,}")

# Latihan 2: Class "Kalkulator"
# TODO: Buat class Kalkulator dengan method tambah, kurang, kali, bagi
class Kalkulator:
    def __init__(self):
        self.history = []
    
    def tambah(self, a, b):
        hasil = a + b
        self.history.append(f"{a} + {b} = {hasil}")
        return hasil
    
    def kurang(self, a, b):
        hasil = a - b
        self.history.append(f"{a} - {b} = {hasil}")
        return hasil
    
    def kali(self, a, b):
        hasil = a * b
        self.history.append(f"{a} * {b} = {hasil}")
        return hasil
    
    def bagi(self, a, b):
        hasil = a / b if b != 0 else "Error"
        self.history.append(f"{a} / {b} = {hasil}")
        return hasil
    
    def get_history(self):
        return self.history

kalk = Kalkulator()
print(f"\n10 + 5 = {kalk.tambah(10, 5)}")
print(f"10 - 5 = {kalk.kurang(10, 5)}")
print(f"History: {kalk.get_history()}")

# ------------------------------------------------------------------
# Bagian 3: Property dan Setter
# ------------------------------------------------------------------
print("\n--- Bagian 3: Property dan Setter ---")

# Contoh
class Siswa:
    def __init__(self, nama, nilai):
        self._nama = nama
        self._nilai = nilai
    
    @property
    def nama(self):
        return self._nama
    
    @property
    def nilai(self):
        return self._nilai
    
    @nilai.setter
    def nilai(self, value):
        if 0 <= value <= 100:
            self._nilai = value
        else:
            raise ValueError("Nilai harus antara 0-100")
    
    def grade(self):
        if self._nilai >= 90:
            return "A"
        elif self._nilai >= 80:
            return "B"
        elif self._nilai >= 70:
            return "C"
        elif self._nilai >= 60:
            return "D"
        else:
            return "E"

siswa = Siswa("Budi", 85)
print(f"Siswa: {siswa.nama}, Nilai: {siswa.nilai}, Grade: {siswa.grade()}")

try:
    siswa.nilai = 110
except ValueError as e:
    print(f"Error: {e}")

# ------------------------------------------------------------------
# Bagian 4: Class Method dan Static Method
# ------------------------------------------------------------------
print("\n--- Bagian 4: Class Method dan Static Method ---")

class Matematika:
    @staticmethod
    def tambah(a, b):
        return a + b
    
    @classmethod
    def info_kelas(cls):
        return f"Kelas {cls.__name__} - Utility matematika"

print(f"Static: 3 + 4 = {Matematika.tambah(3, 4)}")
print(f"Class method: {Matematika.info_kelas()}")

# ------------------------------------------------------------------
# Bagian 5: Inheritance
# ------------------------------------------------------------------
print("\n--- Bagian 5: Inheritance ---")

# Parent class
class Hewan:
    def __init__(self, nama):
        self.nama = nama
    
    def suara(self):
        return "Suara hewan"
    
    def info(self):
        return f"Hewan: {self.nama}"

# Child class
class Kucing(Hewan):
    def __init__(self, nama, ras):
        super().__init__(nama)
        self.ras = ras
    
    def suara(self):
        return "Meong!"
    
    def info(self):
        return f"Kucing {self.ras}: {self.nama}"

kucing1 = Kucing("Kitty", "Persia")
print(kucing1.info())
print(f"Suara: {kucing1.suara()}")

# Latihan 3: Inheritance - Karyawan
# TODO: Buat class Karyawan (nama, gaji_pokok)
# Buat class KaryawanTetap(Karyawan) yang tambah tunjangan dan hitung total
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok
    
    def info(self):
        return f"{self.nama}: Rp{self.gaji_pokok:,}"

class KaryawanTetap(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan
    
    def total_gaji(self):
        return self.gaji_pokok + self.tunjangan
    
    def info(self):
        return f"{self.nama}: Rp{self.total_gaji():,} (Pokok: Rp{self.gaji_pokok:,}, Tunjangan: Rp{self.tunjangan:,})"

karyawan = KaryawanTetap("Andi", 5000000, 1000000)
print(f"\n{karyawan.info()}")
print(f"Total gaji: Rp{karyawan.total_gaji():,}")

# ------------------------------------------------------------------
# Bagian 6: Multiple Inheritance
# ------------------------------------------------------------------
print("\n--- Bagian 6: Multiple Inheritance ---")

class Printer:
    def print_dokumen(self, dokumen):
        return f"Mencetak: {dokumen}"

class Scanner:
    def scan_dokumen(self):
        return "Memindai dokumen..."

class PrinterScanner(Printer, Scanner):
    pass

ps = PrinterScanner()
print(ps.print_dokumen("Laporan.pdf"))
print(ps.scan_dokumen())

# ------------------------------------------------------------------
# Bagian 7: Latihan Mandiri - Sistem Parkir
# ------------------------------------------------------------------
print("\n--- Bagian 7: Latihan Mandiri - Sistem Parkir ---")
print("Buat sistem parkir sederhana")

class Kendaraan:
    def __init__(self, plat, jenis, jam_masuk):
        self.plat = plat
        self.jenis = jenis
        self.jam_masuk = jam_masuk
    
    def info(self):
        return f"{self.jenis} - {self.plat} - Masuk: {self.jam_masuk}:00"

class KendaraanMotor(Kendaraan):
    def biaya(self, jam_keluar):
        durasi = jam_keluar - self.jam_masuk
        return durasi * 2000

class KendaraanMobil(Kendaraan):
    def biaya(self, jam_keluar):
        durasi = jam_keluar - self.jam_masuk
        return durasi * 5000

motor = KendaraanMotor("B 1234 ABC", "Motor", 8)
mobil = KendaraanMobil("B 5678 XYZ", "Mobil", 8)

print(f"\n{motor.info()}")
print(f"Biaya parkir (keluar jam 14): Rp{motor.biaya(14):,}")
print(f"\n{mobil.info()}")
print(f"Biaya parkir (keluar jam 14): Rp{mobil.biaya(14):,}")

print("\n" + "=" * 50)
print("Selesaikan semua bagian di atas!")
print("=" * 50)
