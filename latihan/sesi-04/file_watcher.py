#!/usr/bin/env python3
"""
Contoh File System Monitoring dengan watchdog
Membutuhkan: pip install watchdog

Tanpa polling - menggunakan OS-level file watching
"""

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler, FileCreatedEvent, FileModifiedEvent, FileDeletedEvent
    WATCHDOG_AVAILABLE = True
except ImportError:
    WATCHDOG_AVAILABLE = False
    print("[ERROR] watchdog tidak terinstall!")
    print("[ERROR] Jalankan: pip install watchdog")


import time
from pathlib import Path
from datetime import datetime


# ============================================================
# CONTOH 1: Basic File Watcher
# ============================================================

class MyFileHandler(FileSystemEventHandler):
    """Handler untuk file events"""
    
    def on_created(self, event):
        """Dipanggil saat file baru dibuat"""
        if not event.is_directory:
            print(f"    [CREATE] File baru: {event.src_path}")
    
    def on_modified(self, event):
        """Dipanggil saat file diubah"""
        if not event.is_directory:
            print(f"    [MODIFY] File diubah: {event.src_path}")
    
    def on_deleted(self, event):
        """Dipanggil saat file dihapus"""
        if not event.is_directory:
            print(f"    [DELETE] File dihapus: {event.src_path}")
    
    def on_moved(self, event):
        """Dipanggil saat file dipindah"""
        if not event.is_directory:
            print(f"    [MOVE] File dipindah: {event.src_path} -> {event.dest_path}")


def contoh_basic_watcher():
    """Contoh basic file watcher"""
    print("\n--- Contoh 1: Basic File Watcher ---")
    
    # Buat directory untuk monitoring
    watch_dir = Path("watched_folder")
    watch_dir.mkdir(exist_ok=True)
    
    # Setup observer
    event_handler = MyFileHandler()
    observer = Observer()
    observer.schedule(event_handler, str(watch_dir), recursive=False)
    
    # Mulai observing
    observer.start()
    print(f"    [WATCH] Memulai monitoring: {watch_dir}")
    print("    [WATCH] Tekan Ctrl+C untuk berhenti")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n    [STOP] Monitoring berhenti")
    
    observer.join()


# ============================================================
# CONTOH 2: Custom Event Handler dengan Logging
# ============================================================

class LoggingFileHandler(FileSystemEventHandler):
    """File handler dengan logging"""
    
    def __init__(self):
        self.events = []
    
    def _log_event(self, event_type, path):
        """Log event"""
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        entry = {
            "time": timestamp,
            "type": event_type,
            "path": path,
        }
        self.events.append(entry)
        print(f"    [{timestamp}] {event_type}: {Path(path).name}")
    
    def on_created(self, event):
        if not event.is_directory:
            self._log_event("CREATE", event.src_path)
    
    def on_modified(self, event):
        if not event.is_directory:
            self._log_event("MODIFY", event.src_path)
    
    def on_deleted(self, event):
        if not event.is_directory:
            self._log_event("DELETE", event.src_path)
    
    def show_history(self):
        """Tampilkan history events"""
        print("\n    [HISTORY] Event log:")
        for entry in self.events:
            print(f"      {entry['time']}: {entry['type']} - {Path(entry['path']).name}")


def contoh_logging_watcher():
    """Contoh file watcher dengan logging"""
    print("\n--- Contoh 2: Logging File Watcher ---")
    
    # Buat directory
    watch_dir = Path("watched_folder")
    watch_dir.mkdir(exist_ok=True)
    
    # Setup
    handler = LoggingFileHandler()
    observer = Observer()
    observer.schedule(handler, str(watch_dir), recursive=True)
    observer.start()
    
    print(f"    [WATCH] Monitoring: {watch_dir}")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        handler.show_history()
        print("\n    [STOP] Selesai")
    
    observer.join()


# ============================================================
# CONTOH 3: File Watcher dengan Filter
# ============================================================

class FilteredFileHandler(FileSystemEventHandler):
    """Handler dengan filter tertentu"""
    
    def __init__(self, extensions=None):
        """
        Parameters:
            extensions: List ekstensi file yang ingin di-watch
                       e.g., ['.py', '.txt', '.json']
        """
        self.extensions = extensions or []
        self.on_change_callback = None
    
    def set_callback(self, callback):
        """Set callback saat file berubah"""
        self.on_change_callback = callback
    
    def _should_watch(self, path):
        """Cek apakah file harus di-watch"""
        if not self.extensions:
            return True
        
        file_ext = Path(path).suffix.lower()
        return file_ext in self.extensions
    
    def on_created(self, event):
        if not event.is_directory and self._should_watch(event.src_path):
            if self.on_change_callback:
                self.on_change_callback("CREATE", event.src_path)
    
    def on_modified(self, event):
        if not event.is_directory and self._should_watch(event.src_path):
            if self.on_change_callback:
                self.on_change_callback("MODIFY", event.src_path)


def contoh_filtered_watcher():
    """Contoh filtered file watcher"""
    print("\n--- Contoh 3: Filtered File Watcher ---")
    
    # Watch hanya file Python
    def handle_change(event_type, path):
        print(f"    [PYTHON] {event_type}: {Path(path).name}")
    
    handler = FilteredFileHandler(extensions=['.py', '.txt'])
    handler.set_callback(handle_change)
    
    watch_dir = Path("watched_folder")
    watch_dir.mkdir(exist_ok=True)
    
    observer = Observer()
    observer.schedule(handler, str(watch_dir), recursive=False)
    observer.start()
    
    print(f"    [WATCH] Hanya memonitor: .py, .txt")
    print("    [WATCH] Tekan Ctrl+C untuk berhenti")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n    [STOP] Selesai")
    
    observer.join()


# ============================================================
# CONTOH 4: Auto-Restart Server (simulasi)
# ============================================================

class AutoRestartHandler(FileSystemEventHandler):
    """Handler untuk auto-restart server saat file berubah"""
    
    def __init__(self):
        self.should_restart = False
    
    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith('.py'):
            print(f"\n    [AUTO-RESTART] File berubah: {event.src_path}")
            print("    [AUTO-RESTART] Server akan restart...")
            self.should_restart = True


def contoh_auto_restart():
    """Contoh auto-restart server"""
    print("\n--- Contoh 4: Auto-Restart Server (simulasi) ---")
    
    # Buat file Python test
    test_file = Path("watched_folder/server.py")
    test_file.write_text("# Server code here")
    
    handler = AutoRestartHandler()
    observer = Observer()
    observer.schedule(handler, str(test_file.parent), recursive=False)
    observer.start()
    
    print(f"    [WATCH] Memonitor file Python...")
    print("    [WATCH] Ubah file untuk trigger auto-restart")
    print("    [WATCH] Tekan Ctrl+C untuk berhenti")
    
    try:
        while True:
            if handler.should_restart:
                print("    [SERVER] Simulating restart...")
                time.sleep(1)
                print("    [SERVER] Server restarted!")
                handler.should_restart = False
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        test_file.unlink(missing_ok=True)
        print("\n    [STOP] Selesai")
    
    observer.join()


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    if not WATCHDOG_AVAILABLE:
        print("\nUntuk menjalankan contoh ini:")
        print("  pip install watchdog")
        exit(1)
    
    print("=" * 50)
    print("CONTOH FILE WATCHER (watchdog)")
    print("=" * 50)
    
    print("\nPilih contoh:")
    print("1. Basic File Watcher")
    print("2. Logging File Watcher")
    print("3. Filtered File Watcher")
    print("4. Auto-Restart Server")
    print("0. Keluar")
    
    choice = input("\nPilihan (0-4): ").strip()
    
    if choice == "1":
        contoh_basic_watcher()
    elif choice == "2":
        contoh_logging_watcher()
    elif choice == "3":
        contoh_filtered_watcher()
    elif choice == "4":
        contoh_auto_restart()
    else:
        print("Selesai!")
