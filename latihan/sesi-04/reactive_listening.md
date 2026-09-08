# Reactive Listening di Python 3

## Apa itu Reactive Listening?

**Reactive Listening** adalah pola pemrograman di mana program **merespons event secara otomatis** tanpa harus menjalankan loop berulang (polling). Program akan "menunggu" event terjadi, lalu langsung merespons.

---

## Polling vs Reactive

### ❌ Polling (Cara Lama)

```python
import time

# Cara buruk: cek terus-menerus
while True:
    if ada_event():
        proses_event()
    time.sleep(1)  # CPU waste!
```

**Masalah:**
- Memboroskan CPU
- Tidak real-time (delay sesuai sleep)
- Sulit di-maintain

### ✅ Reactive (Cara Modern)

```python
# Cara bagus: event-driven
def on_event(data):
    print(f"Event diterima: {data}")

# Daftarkan listener, lalu biarkan jalan
event_bus.on("data_baru", on_event)
event_bus.listen()  # Tunggu event
```

**Kelebihan:**
- Efisien (CPU idle saat tidak ada event)
- Real-time (langsung merespons)
- Mudah di-extend

---

## Konsep Dasar Reactive

### 1. Event Emitter / Observer Pattern

Kelas yang bisa "memancarkan" event dan didengarkan oleh listener lain.

```python
class EventEmitter:
    def __init__(self):
        self._listeners = {}
    
    def on(self, event_name, callback):
        """Daftarkan fungsi yang akan dipanggil saat event terjadi"""
        if event_name not in self._listeners:
            self._listeners[event_name] = []
        self._listeners[event_name].append(callback)
    
    def emit(self, event_name, data=None):
        """Pancarkan event ke semua listener"""
        if event_name in self._listeners:
            for callback in self._listeners[event_name]:
                callback(data)
```

### 2. Callback Function

Fungsi yang "dipinjamkan" ke fungsi lain, untuk dipanggil saat kondisi tertentu terpenuhi.

```python
def ketika_data_diterima(data):
    print(f"Data baru: {data}")

# Callback dikirim ke fungsi lain
file_watcher.on_change(ketika_data_diterima)
```

### 3. Async Event Loop

Menggunakan `async/await` untuk menangani event tanpa blocking.

```python
import asyncio

async def tunggu_event():
    event = asyncio.Event()
    
    # Tunggu sampai event di-set (tidak ada loop!)
    await event.wait()
    print("Event diterima!")
```

---

## Cara Kerja Reactive Listening

```
┌─────────────────────────────────────────────────────┐
│                  REACTIVE LISTENING                 │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────┐    event    ┌──────────────────┐     │
│  │  Source   │ ──────────▶│  Event Listener  │     │
│  │ (File,   │            │  (Callback func) │     │
│  │  Socket, │            │                  │     │
│  │  Signal) │            └──────────────────┘     │
│  └──────────┘                   │                  │
│       │                         │                  │
│       │    ┌────────────────────┘                  │
│       │    │                                       │
│       ▼    ▼                                       │
│  ┌──────────────────┐                             │
│  │  Event Handler   │                             │
│  │  (Proses data)   │                             │
│  └──────────────────┘                             │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## Metode Reactive di Python

| Metode | Use Case | Module |
|--------|----------|--------|
| **Observer Pattern** | Custom event system | Pure Python |
| **asyncio** | Async I/O operations | `asyncio` (built-in) |
| **Signal Handling** | OS signal (Ctrl+C) | `signal` (built-in) |
| **File Watcher** | Monitor file changes | `watchdog` (pip) |
| **Socket Listener** | Network events | `socket` (built-in) |

---

## Contoh Sederhana

### Contoh 1: Timer tanpa Sleep

```python
import asyncio

async def timer(detik, pesan):
    await asyncio.sleep(detik)
    print(pesan)

async def main():
    # Jalankan 3 timer secara bersamaan
    await asyncio.gather(
        timer(1, "Timer 1 selesai"),
        timer(2, "Timer 2 selesai"),
        timer(3, "Timer 3 selesai"),
    )

asyncio.run(main())
# Output setelah 3 detik:
# Timer 1 selesai
# Timer 2 selesai
# Timer 3 selesai
```

### Contoh 2: Watch File Tanpa Polling

```python
import asyncio
from pathlib import Path

async def watch_file(path):
    last_mtime = Path(path).stat().st_mtime
    
    while True:
        current_mtime = Path(path).stat().st_mtime
        if current_mtime != last_mtime:
            print(f"File berubah! {path}")
            last_mtime = current_mtime
        await asyncio.sleep(0.1)  # Small delay, bukan polling

# Jalankan
asyncio.run(watch_file("data.txt"))
```

### Contoh 3: Signal Handler

```python
import signal
import sys

def cleanup(signum, frame):
    print(f"\nSignal {signum} diterima!")
    print("Bersih-bersih...")
    sys.exit(0)

# Tangkap Ctrl+C
signal.signal(signal.SIGINT, cleanup)

print("Program berjalan... Tekan Ctrl+C untuk keluar")
while True:
    pass
```

---

## Keuntungan Reactive Listening

1. **Efisien** - Tidak membuang CPU saat tidak ada event
2. **Real-time** - Langsung merespons saat event terjadi
3. **Scalable** - Bisa handle banyak event sekaligus
4. **Clean Code** - Lebih mudah dibaca dan di-maintain
5. **Non-blocking** - Program lain bisa jalan berbarengan

---

## Latihan

1. Buat `EventEmitter` yang bisa mendengarkan multiple events
2. Buat file watcher yang mendeteksi create, modify, delete
3. Buat program yang graceful shutdown saat Ctrl+C

---

## File Contoh

| File | Deskripsi |
|------|-----------|
| `observer_pattern.py` | Contoh Observer Pattern |
| `asyncio_example.py` | Contoh asyncio event loop |
| `signal_handler.py` | Contoh Signal Handling |
| `file_watcher.py` | Contoh File Monitoring |
