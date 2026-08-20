# Sesi 03: Conditional & Looping

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari cara mengontrol alur program:
- **Conditional**: if, elif, else untuk percabangan
- **For Loop**: perulangan dengan for dan range()
- **While Loop**: perulangan berdasarkan kondisi
- **Kontrol Loop**: break, continue, dan else pada loop

## Yang Akan Dilatihkan

1. Membuat percabangan dengan if/elif/else
2. Mengulang kode dengan for dan while
3. Mengontrol alur loop dengan break dan continue
4. Menggunakan range() untuk iterasi angka

## Instruksi

1. Baca setiap bagian soal di `soal.py`
2. Lengkapi bagian yang ditandai dengan `# TODO`
3. Jalankan file dengan `python3 soal.py`
4. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### If-Elif-Else
```python
if nilai >= 90:
    grade = "A"
elif nilai >= 80:
    grade = "B"
else:
    grade = "C"
```

### For Loop
```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

for buah in ["apel", "jeruk"]:
    print(buah)
```

### While Loop
```python
while count < 5:
    print(count)
    count += 1
```

### Break & Continue
```python
for i in range(10):
    if i == 5:
        break    # Keluar dari loop
    if i % 2 == 0:
        continue # Skip iterasi
    print(i)
```
