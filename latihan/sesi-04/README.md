# Sesi 04: Function & Lambda

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari cara membuat kode yang reusable:
- **Function**: def, parameter, return value
- **Default Parameter & Variadic Args**: *args, **kwargs
- **Variable Scope**: local vs global
- **Lambda**: anonymous function untuk operasi sederhana

## Yang Akan Dilatihkan

1. Membuat function dengan parameter dan return
2. Menggunakan default parameter
3. Memahami scope variable
4. Menggunakan lambda expression
5. Higher-order functions (map, filter, reduce)

## Instruksi

1. Baca setiap bagian soal di `soal.py`
2. Lengkapi bagian yang ditandai dengan `# TODO`
3. Jalankan file dengan `python3 soal.py`
4. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### Function Dasar
```python
def tambah(a, b):
    return a + b

hasil = tambah(3, 5)
```

### Default Parameter
```python
def sapa(nama, pesan="Halo"):
    return f"{pesan}, {nama}!"
```

### Lambda
```python
kali = lambda a, b: a * b
print(kali(3, 4))  # 12
```

### Scope
```python
x = 10  # Global

def ubah():
    global x
    x = 20  # Mengubah global
```
