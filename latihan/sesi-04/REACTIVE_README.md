# Reactive Listening di Python 3

## Apa itu Reactive Listening?

**Reactive Listening** adalah pola pemrograman di mana program **merespons event secara otomatis** tanpa harus menjalankan loop berulang (polling). Program akan "menunggu" event terjadi, lalu langsung merespons.

---

## Mengapa Reactive?

| Pendekatan | Contoh | Masalah |
|------------|--------|---------|
| **Polling** | `while True: cek(); sleep(1)` | CPU waste, delay |
| **Reactive** | `event.on_change(callback)` | Efisien, real-time |

---

## File Contoh

| File | Deskripsi | Module |
|------|-----------|--------|
| `observer_pattern.py` | Observer Pattern dasar | Pure Python |
| `asyncio_example.py` | Async event loop | `asyncio` (built-in) |
| `signal_handler.py` | Tangkap OS signals | `signal` (built-in) |
| `file_watcher.py` | Monitor file changes | `watchdog` (pip) |

---

## Cara Menjalankan

```bash
# Install watchdog (jika belum)
pip install watchdog

# Jalankan contoh
python3 observer_pattern.py
python3 asyncio_example.py
python3 signal_handler.py
python3 file_watcher.py
```

---

## Ringkasan Konsep

### 1. Observer Pattern
Kelas `EventEmitter` yang bisa memancarkan event dan didengarkan listener.

### 2. Asyncio
Event loop bawaan Python untuk async/await tanpa blocking.

### 3. Signal Handling
Menangkap OS signals seperti SIGINT (Ctrl+C) dan SIGTERM.

### 4. File Watcher
Monitor file changes menggunakan OS-level file watching (bukan polling).

---

## Keuntungan

1. **Efisien** - Tidak membuang CPU
2. **Real-time** - Langsung merespons
3. **Scalable** - Handle banyak event
4. **Clean Code** - Mudah di-maintain

---

## Latihan

1. Buat `EventEmitter` yang support async listeners
2. Buat file watcher yang monitor multiple directories
3. Buat program dengan graceful shutdown

---

## Referensi

- [Python asyncio docs](https://docs.python.org/3/library/asyncio.html)
- [Python signal docs](https://docs.python.org/3/library/signal.html)
- [watchdog GitHub](https://github.com/gorakhargosh/watchdog)
