#!/usr/bin/env python3
"""
Contoh Asyncio Event Loop untuk Reactive Listening
"""

import asyncio
import inspect
from pathlib import Path


# ============================================================
# CONTOH 1: Timer tanpa Sleep Blocking
# ============================================================

async def timer(detik, pesan):
    """Tunggu detik tertentu, lalu cetak pesan"""
    print(f"    [TIMER] Mulai countdown {detik} detik...")
    await asyncio.sleep(detik)
    print(f"    [TIMER] {pesan}")


async def contoh_timer():
    """Jalankan beberapa timer secara bersamaan"""
    print("\n--- Contoh 1: Timer Bersamaan ---")
    
    # Jalankan 3 timer secara parallel (bukan sequential!)
    await asyncio.gather(
        timer(1, "Timer 1 selesai (1 detik)"),
        timer(2, "Timer 2 selesai (2 detik)"),
        timer(3, "Timer 3 selesai (3 detik)"),
    )
    print("    Semua timer selesai!\n")


# ============================================================
# CONTOH 2: Async Event System
# ============================================================

class AsyncEventEmitter:
    """Event emitter yang support async listeners"""
    
    def __init__(self):
        self._listeners = {}
    
    def on(self, event_name, callback):
        """Daftarkan listener"""
        if event_name not in self._listeners:
            self._listeners[event_name] = []
        self._listeners[event_name].append(callback)
    
    async def emit(self, event_name, data=None):
        """Pancarkan event ke semua listener"""
        print(f"\n    [EVENT] '{event_name}' dipancarkan")
        if event_name in self._listeners:
            # Jalankan semua listener secara parallel
            tasks = []
            for callback in self._listeners[event_name]:
                if inspect.iscoroutinefunction(callback):
                    tasks.append(callback(data))
                else:
                    callback(data)
            if tasks:
                await asyncio.gather(*tasks)


async def contoh_async_event():
    """Contoh async event system"""
    print("\n--- Contoh 2: Async Event System ---")
    
    emitter = AsyncEventEmitter()
    
    async def proses_data(data):
        """Proses data (async)"""
        await asyncio.sleep(0.5)  # Simulasi proses
        print(f"    [PROSES] Data diproses: {data}")
    
    async def simpan_database(data):
        """Simpan ke database (async)"""
        await asyncio.sleep(0.3)  # Simulasi DB write
        print(f"    [DB] Tersimpan: {data}")
    
    def log(data):
        """Log (sync)"""
        print(f"    [LOG] {data}")
    
    # Daftarkan listeners
    emitter.on("data_baru", proses_data)
    emitter.on("data_baru", simpan_database)
    emitter.on("data_baru", log)
    
    # Simulasi data masuk
    await emitter.emit("data_baru", {"id": 1, "nilai": 42})
    await emitter.emit("data_baru", {"id": 2, "nilai": 100})


# ============================================================
# CONTOH 3: File Watcher dengan asyncio
# ============================================================

async def watch_file(path, interval=0.5):
    """
    Monitor file tanpa polling yang membuang CPU
    Menggunakan asyncio.sleep yang efisien
    """
    file_path = Path(path)
    
    if not file_path.exists():
        print(f"    [ERROR] File tidak ditemukan: {path}")
        return
    
    last_mtime = file_path.stat().st_mtime
    print(f"    [WATCH] Mulai memonitor: {path}")
    
    try:
        while True:
            await asyncio.sleep(interval)
            current_mtime = file_path.stat().st_mtime
            
            if current_mtime != last_mtime:
                print(f"    [CHANGE] File berubah! {path}")
                last_mtime = current_mtime
                
                # Baca isi file
                content = file_path.read_text()
                print(f"    [CONTENT] Isi: {content[:50]}...")
                
    except asyncio.CancelledError:
        print(f"    [STOP] Berhenti memonitor: {path}")


async def contoh_file_watcher():
    """Contoh file watcher"""
    print("\n--- Contoh 3: File Watcher ---")
    
    # Buat file test
    test_file = Path("test_watch.txt")
    test_file.write_text("Initial content")
    
    # Jalankan watcher (akan di-cancel setelah beberapa saat)
    watch_task = asyncio.create_task(watch_file(str(test_file)))
    
    # Simulasi edit file
    await asyncio.sleep(1)
    test_file.write_text("Modified content!")
    
    await asyncio.sleep(1)
    test_file.write_text("Final content!!")
    
    # Berhenti setelah 3 detik
    await asyncio.sleep(1)
    watch_task.cancel()
    try:
        await watch_task
    except asyncio.CancelledError:
        pass
    
    # Cleanup
    test_file.unlink()


# ============================================================
# CONTOH 4: Queue-based Event Processing
# ============================================================

async def contoh_queue():
    """Contoh menggunakan Queue untuk event processing"""
    print("\n--- Contoh 4: Queue-based Event Processing ---")
    
    queue = asyncio.Queue()
    
    async def producer():
        """Produksi event"""
        for i in range(5):
            await asyncio.sleep(0.3)
            item = {"id": i, "data": f"Item {i}"}
            await queue.put(item)
            print(f"    [PRODUCER] Produksi: {item}")
        
        # Tandai selesai
        await queue.put(None)
    
    async def consumer():
        """Konsumsi event"""
        while True:
            item = await queue.get()
            if item is None:
                break
            
            await asyncio.sleep(0.2)  # Simulasi proses
            print(f"    [CONSUMER] Proses: {item}")
            queue.task_done()
    
    # Jalankan producer dan consumer parallel
    await asyncio.gather(producer(), consumer())


# ============================================================
# MAIN
# ============================================================

async def main():
    """Jalankan semua contoh"""
    print("=" * 50)
    print("CONTOH ASYNCIO REACTIVE LISTENING")
    print("=" * 50)
    
    await contoh_timer()
    await contoh_async_event()
    await contoh_file_watcher()
    await contoh_queue()
    
    print("\n" + "=" * 50)
    print("SELESAI!")
    print("=" * 50)


if __name__ == "__main__":
    asyncio.run(main())
