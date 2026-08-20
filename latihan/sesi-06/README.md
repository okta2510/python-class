# Sesi 06: Module, JSON, Regex, PIP

## Ringkasan Materi

Pada sesi ini, Anda akan mempelajari cara memperluas Python dengan library:
- **Module**: Import dan menggunakan module bawaan dan custom
- **JSON**: Serialisasi dan deserialisasi data JSON
- **Regex**: Pencarian dan validasi pola teks
- **PIP**: Instalasi package pihak ketiga

## Yang Akan Dilatihkan

1. Membuat dan mengimport module sendiri
2. Bekerja dengan data JSON
3. Menggunakan regex untuk validasi
4. Menginstall package dengan PIP

## Instruksi

1. Baca setiap bagian soal di `soal.py`
2. Lengkapi bagian yang ditandai dengan `# TODO`
3. Jalankan file dengan `python3 soal.py`
4. Cek jawaban di `jawaban.py` jika stuck

## Konsep Dasar

### Import Module
```python
import math
from math import sqrt
from datetime import datetime as dt
```

### JSON
```python
import json
data = json.loads('{"nama": "Andi"}')
json_str = json.dumps(data, indent=2)
```

### Regex
```python
import re
match = re.search(r'\d+', "umur 20")
email = re.match(r'[\w\.]+@[\w\.]+', "test@example.com")
```

### PIP
```bash
pip install requests
pip list
pip uninstall requests
```
