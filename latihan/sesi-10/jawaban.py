#!/usr/bin/env python3
"""
Sesi 10: Jawaban Final Project - Student Management System
"""

import json
import os
from datetime import datetime

from tabulate import tabulate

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
        if self.cari_by_npm(npm) is not None:
            raise ValueError(f"Siswa dengan NPM {npm} sudah ada!")
        
        siswa_baru = Siswa(npm, nama, jurusan, nilai)
        self.daftar_siswa.append(siswa_baru)
        return siswa_baru
    
    def lihat_semua(self):
        return [siswa.to_dict() for siswa in self.daftar_siswa]
    
    def cari_by_npm(self, npm):
        for siswa in self.daftar_siswa:
            if siswa.npm == npm:
                return siswa
        return None
    
    def update_siswa(self, npm, nama=None, jurusan=None):
        siswa = self.cari_by_npm(npm)
        if not siswa:
            return False
        
        if nama:
            siswa.nama = nama
        if jurusan:
            siswa.jurusan = jurusan
        
        return True
    
    def hapus_siswa(self, npm):
        siswa = self.cari_by_npm(npm)
        if siswa:
            self.daftar_siswa.remove(siswa)
            return True
        return False
    
    def simpan_data(self):
        data = [siswa.to_dict() for siswa in self.daftar_siswa]
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=2)
    
    def muat_data(self):
        if not os.path.exists(self.file_path):
            return
        
        try:
            with open(self.file_path, "r") as f:
                data = json.load(f)
            
            self.daftar_siswa = [Siswa.from_dict(item) for item in data]
        except (json.JSONDecodeError, KeyError):
            self.daftar_siswa = []
    
    def tampilkan_tabel(self):
        if not self.daftar_siswa:
            print("Tidak ada data siswa.")
            return
        
        data_tabel = []
        for siswa in self.daftar_siswa:
            data_tabel.append([
                siswa.npm,
                siswa.nama,
                siswa.jurusan,
                f"{siswa.hitung_rata_rata():.1f}" if siswa.nilai else "-"
            ])
        
        print(tabulate(
            data_tabel,
            headers=["NPM", "Nama", "Jurusan", "Rata-Rata"],
            tablefmt="fancy_grid"
        ))
    
    def tampilkan_laporan_nilai(self):
        if not self.daftar_siswa:
            print("Tidak ada data siswa.")
            return
        
        print("\n--- Laporan Nilai Kelas ---")
        
        data_laporan = []
        for siswa in self.daftar_siswa:
            rata = siswa.hitung_rata_rata()
            grade = "A" if rata >= 90 else "B" if rata >= 80 else "C" if rata >= 70 else "D" if rata >= 60 else "E"
            nilai_str = ", ".join([f"{k}:{v}" for k, v in siswa.nilai.items()]) if siswa.nilai else "Belum ada"
            data_laporan.append([
                siswa.npm,
                siswa.nama,
                nilai_str,
                f"{rata:.1f}" if siswa.nilai else "-",
                grade
            ])
        
        print(tabulate(
            data_laporan,
            headers=["NPM", "Nama", "Nilai", "Rata", "Grade"],
            tablefmt="fancy_grid"
        ))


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
    
    # Tambah data contoh jika file kosong
    if not sms.daftar_siswa:
        try:
            sms.tambah_siswa("2024001", "Andi", "Informatika", {"Algoritma": 85, "Basis Data": 90, "Web": 78})
            sms.tambah_siswa("2024002", "Budi", "Sistem Informasi", {"Algoritma": 75, "Basis Data": 88, "Web": 92})
            sms.tambah_siswa("2024003", "Citra", "Informatika", {"Algoritma": 90, "Basis Data": 85, "Web": 88})
            sms.tambah_siswa("2024004", "Dewi", "Informatika", {"Algoritma": 95, "Basis Data": 88, "Web": 92})
            sms.simpan_data()
        except ValueError:
            pass
    
    while True:
        menu()
        
        try:
            pilihan = input("\nPilih menu (1-8): ").strip()
            
            if pilihan == "1":
                print("\n--- Tambah Siswa ---")
                npm = input("NPM: ").strip()
                nama = input("Nama: ").strip()
                jurusan = input("Jurusan: ").strip()
                
                if not npm or not nama or not jurusan:
                    print("Error: NPM, Nama, dan Jurusan harus diisi!")
                    continue
                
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
                npm = input("Masukkan NPM: ").strip()
                siswa = sms.cari_by_npm(npm)
                if siswa:
                    print(f"\nDitemukan: {siswa}")
                    print(f"Jurusan: {siswa.jurusan}")
                    print(f"Nilai: {siswa.nilai if siswa.nilai else 'Belum ada'}")
                    print(f"Rata-rata: {siswa.hitung_rata_rata():.1f}")
                else:
                    print("Siswa tidak ditemukan!")
            
            elif pilihan == "4":
                print("\n--- Update Siswa ---")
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
                sms.simpan_data()
                print("Data tersimpan. Terima kasih! Program selesai.")
                break
            
            else:
                print("Pilihan tidak valid!")
        
        except KeyboardInterrupt:
            print("\nProgram dihentikan oleh user.")
            sms.simpan_data()
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
