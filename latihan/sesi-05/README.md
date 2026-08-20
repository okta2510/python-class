# Sesi 05: Object Oriented Programming (OOP)

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari konsep pemrograman berbasis objek:
- **Class & Object**: Blueprint dan instance
- **Attribute**: Data yang dimiliki object
- **Method**: Fungsi yang dimiliki class
- **Constructor**: `__init__` untuk inisialisasi object
- **Inheritance**: Pewarisan atribut dan method antar class

## Yang Akan Dilatiharkan

1. Membuat class dan object
2. Menggunakan constructor `__init__`
3. Membuat method pada class
4. Memahami `self`
5. Menerapkan inheritance dasar

## Instruksi

1. Baca setiap bagian soal di `soal.py`
2. Lengkapi bagian yang ditandai dengan `# TODO`
3. Jalankan file dengan `python3 soal.py`
4. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### Class Dasar
```python
class Mahasiswa:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur
    
    def sapa(self):
        return f"Halo, saya {self.nama}"

andi = Mahasiswa("Andi", 20)
print(andi.sapa())
```

### Inheritance
```python
class Mahasiswa:
    def __init__(self, nama):
        self.nama = nama

class MahasiswaAktif(Mahasiswa):
    def __init__(self, nama, npm):
        super().__init__(nama)
        self.npm = npm
```
