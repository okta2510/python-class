#!/usr/bin/env python3
"""
Sesi 10: Final Project - Student Management System
"""

import json
import os
from datetime import datetime

# Cek tabulate
try:
    from tabulate import tabulate
except ImportError:
    print("ERROR: Library 'tabulate' belum terinstall!")
    print("Install dengan: pip install tabulate")
    exit(1)

print("=" * 50)
print("FINAL PROJECT - STUDENT MANAGEMENT SYSTEM")
print("=" * 50)

# ==================================================================
# KONSEP 1: Class & Object (OOP)
# ==================================================================

class Siswa:
    def __init__(self, npm, nama, jurusan, nilai=None):
        self.npm = npm
        self.nama = nama
        self.jurusan = jurusan
        self.nilai = nilai if nilai is not None else {}
    
    def hitung_rata_rata(self):
        if not self.nilai:
            return 0.0
        return sum(self.nilai.values()) / len(self.nilai)
    
    def to_dict(self):
        return {
            "npm": self.npm,
            "nama": self.nama,
            "jurusan": self.jurusan,
            "nilai": self.nilai
        }
    
    @staticmethod
    def from_dict(data):
        return Siswa(
            data["npm"],
            data["nama"],
            data["jurusan"],
            data.get("nilai", {})
        )
    
    def __str__(self):
        return f"{self.npm} - {self.nama} ({self.jurusan})"


# ==================================================================
# KONSEP 2: Class Manajemen dengan CRUD
# ==================================================================

class ManajemenSiswa:
    def __init__(self, file_path="data_siswa.json"):
        self.file_path = file_path
        self.daftar_siswa = []
        self.muat_data()
    
    def tambah_siswa(self, npm, nama, jurusan, nilai=None):
        # TODO: Cek apakah NPM sudah ada
        # Jika ada, raise ValueError
        # Jika tidak, buat Siswa baru dan tambahkan ke daftar
        pass
    
    def lihat_semua(self):
        # TODO: Return list of dict untuk ditampilkan
        pass
    
    def cari_by_npm(self, npm):
        # TODO: Cari siswa berdasarkan NPM
        # Return Siswa object atau None
        pass
    
    def update_siswa(self, npm, nama=None, jurusan=None):
        # TODO: Update data siswa
        # Jika ditemukan, update field yang diberikan
        # Return True jika berhasil, False jika tidak
        pass
    
    def hapus_siswa(self, npm):
        # TODO: Hapus siswa berdasarkan NPM
        # Return True jika berhasil, False jika tidak
        pass
    
    def simpan_data(self):
        # TODO: Simpan daftar_siswa ke JSON file
        pass
    
    def muat_data(self):
        # TODO: Muat data dari JSON file jika ada
        # Handle FileNotFoundError
        pass
    
    def tampilkan_tabel(self):
        # TODO: Tampilkan semua siswa dalam format tabel dengan tabulate
        pass
    
    def tampilkan_laporan_nilai(self):
        # TODO: Tampilkan laporan nilai dengan rata-rata
        pass


# ==================================================================
# KONSEP 3: Menu Interaktif (Input & Output)
# ==================================================================

def menu():
    print("\n" + "=" * 50)
    print("MENU STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Tambah Siswa")
    print("2. Lihat Semua Siswa")
    print("3. Cari Siswa")
    print("4. Update Siswa")
    print("5. Hapus Siswa")
    print("6. Laporan Nilai")
    print("7. Simpan Data")
    print("8. Keluar")
    print("=" * 50)


def main():
    sms = ManajemenSiswa()
    
    while True:
        menu()
        
        try:
            pilihan = input("\nPilih menu (1-8): ").strip()
            
            if pilihan == "1":
                print("\n--- Tambah Siswa ---")
                # TODO: Minta input NPM, nama, jurusan
                npm = input("NPM: ").strip()
                nama = input("Nama: ").strip()
                jurusan = input("Jurusan: ").strip()
                
                try:
                    sms.tambah_siswa(npm, nama, jurusan)
                    print("Siswa berhasil ditambahkan!")
                except ValueError as e:
                    print(f"Error: {e}")
            
            elif pilihan == "2":
                print("\n--- Daftar Siswa ---")
                sms.tampilkan_tabel()
            
            elif pilihan == "3":
                print("\n--- Cari Siswa ---")
                # TODO: Minta input NPM, cari, dan tampilkan hasil
                npm = input("Masukkan NPM: ").strip()
                siswa = sms.cari_by_npm(npm)
                if siswa:
                    print(f"\nDitemukan: {siswa}")
                    print(f"Jurusan: {siswa.jurusan}")
                    print(f"Nilai: {siswa.nilai if siswa.nilai else 'Belum ada'}")
                else:
                    print("Siswa tidak ditemukan!")
            
            elif pilihan == "4":
                print("\n--- Update Siswa ---")
                # TODO: Minta input NPM, cari, minta data baru
                npm = input("Masukkan NPM: ").strip()
                siswa = sms.cari_by_npm(npm)
                if siswa:
                    nama_baru = input("Nama baru (kosongkan jika tidak mengubah): ").strip()
                    jurusan_baru = input("Jurusan baru (kosongkan jika tidak mengubah): ").strip()
                    
                    sms.update_siswa(
                        npm,
                        nama_baru if nama_baru else None,
                        jurusan_baru if jurusan_baru else None
                    )
                    print("Data siswa berhasil diupdate!")
                else:
                    print("Siswa tidak ditemukan!")
            
            elif pilihan == "5":
                print("\n--- Hapus Siswa ---")
                # TODO: Minta input NPM, hapus
                npm = input("Masukkan NPM: ").strip()
                if sms.hapus_siswa(npm):
                    print("Siswa berhasil dihapus!")
                else:
                    print("Siswa tidak ditemukan!")
            
            elif pilihan == "6":
                print("\n--- Laporan Nilai ---")
                sms.tampilkan_laporan_nilai()
            
            elif pilihan == "7":
                sms.simpan_data()
                print("Data berhasil disimpan!")
            
            elif pilihan == "8":
                print("Terima kasih! Program selesai.")
                break
            
            else:
                print("Pilihan tidak valid!")
        
        except KeyboardInterrupt:
            print("\nProgram dihentikan oleh user.")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
