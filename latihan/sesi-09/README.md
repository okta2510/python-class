# Sesi 09: Tabulate

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari cara menampilkan data dalam format tabel yang rapi menggunakan library `tabulate`:
- **Installasi**: Menginstall package dengan PIP
- **Tabel dari List**: Menampilkan list of lists
- **Tabel dari Dict**: Menampilkan dictionary
- **Format Tabel**: Berbagai format output (grid, pipe, html, dll.)
- **Styling**: Menyesuaikan tampilan tabel

## Yang Akan Dilatihkan

1. Menginstall package dengan PIP
2. Membuat tabel dari list
3. Membuat tabel dari dictionary
4. Memilih format tabel yang sesuai
5. Menggabungkan tabulate dengan data lain

## Instruksi

1. Pastikan tabulate sudah diinstall: `pip install tabulate`
2. Baca setiap bagian soal di `soal.py`
3. Lengkapi bagian yang ditandai dengan `# TODO`
4. Jalankan file dengan `python3 soal.py`
5. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### Instalasi
```bash
pip install tabulate
```

### Basic Usage
```python
from tabulate import tabulate

data = [
    ["Andi", 20, "Informatika"],
    ["Budi", 22, "Sistem Informasi"]
]

print(tabulate(data, headers=["Nama", "Umur", "Jurusan"]))
```

### Format
```python
print(tabulate(data, tablefmt="grid"))    # Grid format
print(tabulate(data, tablefmt="pipe"))    # Markdown format
print(tabulate(data, tablefmt="html"))    # HTML format
```

### From Dictionary
```python
data = [
    {"Nama": "Andi", "Umur": 20},
    {"Nama": "Budi", "Umur": 22}
]

print(tabulate(data, headers="keys"))
```
