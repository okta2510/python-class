# Sesi 02: List, Tuple, Set, Dictionary

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari struktur data koleksi Python:
- **List**: Kumpulan data yang dapat diubah (mutable)
- **Tuple**: Kumpulan data yang tetap (immutable)
- **Set**: Kumpulan data unik tanpa duplikasi
- **Dictionary**: Pasangan key-value untuk data terstruktur

## Yang Akan Dilatihkan

1. Membuat dan memanipulasi list (tambah, hapus, ubah)
2. Menggunakan tuple untuk data tetap
3. Operasi himpunan dengan set
4. Mengelola data dengan dictionary

## Instruksi

1. Baca setiap bagian soal di `soal.py`
2. Lengkapi bagian yang ditandai dengan `# TODO`
3. Jalankan file dengan `python3 soal.py`
4. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### List
```python
buah = ["apel", "jeruk", "mangga"]
buah.append("pisang")      # Tambah
buah[0]                    # Akses index
buah[1:3]                  # Slice
```

### Tuple
```python
koordinat = (10, 20)
x, y = koordinat          # Unpacking
```

### Set
```python
angka = {1, 2, 3, 2}      # Duplikasi diabaikan
angka.add(4)
```

### Dictionary
```python
mahasiswa = {"nama": "Andi", "umur": 20}
mahasiswa["nama"]           # Akses value
mahasiswa.get("alamat", "Tidak ada")  # Get dengan default
```
