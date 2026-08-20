# Sesi 08: Input & Output

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari cara berinteraksi dengan user dan file:
- **Input**: Mengambil input dari user
- **Format String**: f-string, format(), % formatting
- **File Handling**: Membaca dan menulis file
- **Context Manager**: With statement untuk file

## Yang Akan Dilatihkan

1. Mengambil input dari user
2. Memformat output dengan berbagai cara
3. Membaca file teks
4. Menulis file teks (overwrite dan append)
5. Menggunakan context manager

## Instruksi

1. Baca setiap bagian soal di `soal.py`
2. Lengkapi bagian yang ditandai dengan `# TODO`
3. Jalankan file dengan `python3 soal.py`
4. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### Input
```python
nama = input("Masukkan nama: ")
umur = int(input("Masukkan umur: "))
```

### Format String
```python
nama = "Andi"
umur = 20
print(f"Nama: {nama}, Umur: {umur}")
print("Nama: {}, Umur: {}".format(nama, umur))
```

### File Writing
```python
with open("data.txt", "w") as f:
    f.write("Hello World")
```

### File Reading
```python
with open("data.txt", "r") as f:
    content = f.read()
```
