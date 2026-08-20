# Sesi 07: Error Handling

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari cara membuat program yang lebih aman:
- **Jenis Error**: SyntaxError, TypeError, ValueError, dll.
- **Try-Except**: Menangkap dan menangani error
- **Else dan Finally**: Block tambahan untuk try
- **Raise**: Membuat error sendiri

## Yang Akan Dilatihkan

1. Mengidentifikasi jenis error umum
2. Menangkap error dengan try-except
3. Menggunakan else dan finally
4. Membuat custom exception

## Instruksi

1. Baca setiap bagian soal di `soal.py`
2. Lengkapi bagian yang ditandai dengan `# TODO`
3. Jalankan file dengan `python3 soal.py`
4. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### Try-Except
```python
try:
    hasil = 10 / 0
except ZeroDivisionError:
    print("Tidak bisa dibagi dengan nol!")
```

### Multiple Except
```python
try:
    angka = int(input("Masukkan angka: "))
except ValueError:
    print("Input harus angka!")
except ZeroDivisionError:
    print("Tidak bisa dibagi dengan nol!")
```

### Finally
```python
try:
    f = open("file.txt")
    # proses file
finally:
    f.close()  # Selalu dijalankan
```

### Raise
```python
if usia < 0:
    raise ValueError("Usia tidak boleh negatif")
```
