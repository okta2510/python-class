#!/usr/bin/env python3
"""
Contoh Signal Handling untuk Reactive Listening
Menangkap OS signals seperti SIGINT (Ctrl+C) dan SIGTERM
"""

import signal
import sys
import time
from datetime import datetime


# ============================================================
# CONTOH 1: Basic Signal Handler
# ============================================================

def signal_handler(signum, frame):
    """Handler untuk menangkap signal"""
    signal_names = {
        signal.SIGINT: "SIGINT (Ctrl+C)",
        signal.SIGTERM: "SIGTERM (Terminate)",
        signal.SIGHUP: "SIGHUP (Hangup)",
    }
    
    name = signal_names.get(signum, f"Signal {signum}")
    print(f"\n[!] Signal diterima: {name}")
    print("[!] Waktu:", datetime.now().strftime("%H:%M:%S"))
    print("[!] Program akan berhenti dengan graceful...")
    
    # Cleanup di sini
    print("[!] Membersihkan resources...")
    print("[!] Selesai. Goodbye!")
    sys.exit(0)


def contoh_basic_signal():
    """Contoh basic signal handling"""
    print("\n--- Contoh 1: Basic Signal Handler ---")
    
    # Daftarkan handler
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    print("Program berjalan... Tekan Ctrl+C untuk keluar")
    print("(Program tidak akan crash saat Ctrl+C)")
    
    try:
        while True:
            time.sleep(1)
            print(".", end="", flush=True)
    except Exception as e:
        print(f"\nError: {e}")


# ============================================================
# CONTOH 2: Graceful Shutdown dengan State
# ============================================================

class GracefulShutdown:
    """Class untuk handle graceful shutdown"""
    
    def __init__(self):
        self.should_exit = False
        self.current_task = None
        self.cleanup_callbacks = []
    
    def register_cleanup(self, callback):
        """Daftarkan fungsi cleanup"""
        self.cleanup_callbacks.append(callback)
    
    def shutdown(self, signum, frame):
        """Handler untuk shutdown"""
        print(f"\n[SHUTDOWN] Signal {signum} diterima")
        print("[SHUTDOWN] Memulai graceful shutdown...")
        
        self.should_exit = True
        
        # Jalankan semua cleanup callbacks
        for callback in self.cleanup_callbacks:
            try:
                callback()
            except Exception as e:
                print(f"[SHUTDOWN] Error saat cleanup: {e}")
        
        print("[SHUTDOWN] Selesai!")
        sys.exit(0)
    
    def run(self, task_func):
        """Jalankan task dengan graceful shutdown"""
        # Daftarkan signal handlers
        signal.signal(signal.SIGINT, self.shutdown)
        signal.signal(signal.SIGTERM, self.shutdown)
        
        print("[RUN] Tekan Ctrl+C untuk graceful shutdown")
        task_func(self)


def contoh_graceful_shutdown():
    """Contoh graceful shutdown"""
    print("\n--- Contoh 2: Graceful Shutdown ---")
    
    shutdown_manager = GracefulShutdown()
    
    # Cleanup callbacks
    def cleanup_database():
        print("    [CLEANUP] Menutup koneksi database...")
    
    def cleanup_temp_files():
        print("    [CLEANUP] Menghapus file temporary...")
    
    def cleanup_network():
        print("    [CLEANUP] Menutup koneksi network...")
    
    shutdown_manager.register_cleanup(cleanup_database)
    shutdown_manager.register_cleanup(cleanup_temp_files)
    shutdown_manager.register_cleanup(cleanup_network)
    
    # Task yang berjalan
    def my_task(manager):
        counter = 0
        while not manager.should_exit:
            counter += 1
            print(f"    [TASK] Sedang bekerja... ({counter})")
            time.sleep(1)
    
    shutdown_manager.run(my_task)


# ============================================================
# CONTOH 3: Signal Handler untuk Logger
# ============================================================

class SignalLogger:
    """Logger yang mencatat semua signal yang diterima"""
    
    def __init__(self):
        self.signals_received = []
        self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup semua signal handlers"""
        # Tangkap semua signal yang umum
        signals_to_catch = [
            (signal.SIGINT, "SIGINT"),
            (signal.SIGTERM, "SIGTERM"),
            (signal.SIGHUP, "SIGHUP"),
            (signal.SIGUSR1, "SIGUSR1"),
            (signal.SIGUSR2, "SIGUSR2"),
        ]
        
        for signum, name in signals_to_catch:
            try:
                signal.signal(signum, self._handle_signal)
            except (OSError, ValueError):
                # Beberapa signal mungkin tidak didukung
                pass
    
    def _handle_signal(self, signum, frame):
        """Handler untuk semua signal"""
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        signal_name = signal.Signals(signum).name
        
        self.signals_received.append({
            "signal": signal_name,
            "time": timestamp,
        })
        
        print(f"\n[LOG] Signal: {signal_name} pada {timestamp}")
        
        # Contoh: SIGUSR1 untuk reload config
        if signum == signal.SIGUSR1:
            print("[LOG] SIGUSR1 diterima: Reload config!")
            # reload_config()
    
    def show_history(self):
        """Tampilkan history signal"""
        print("\n[LOG] History signal yang diterima:")
        for entry in self.signals_received:
            print(f"    {entry['time']}: {entry['signal']}")


def contoh_signal_logger():
    """Contoh signal logger"""
    print("\n--- Contoh 3: Signal Logger ---")
    
    logger = SignalLogger()
    
    print("Program berjalan...")
    print("- Tekan Ctrl+C untuk SIGINT")
    print("- Kirim SIGHUP: kill -HUP <PID>")
    print("- Kirim SIGUSR1: kill -USR1 <PID>")
    print()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.show_history()
        print("\n[LOG] Program selesai")


# ============================================================
# CONTOH 4: Signal untuk Inter-Process Communication
# ============================================================

def contoh_ipc_signal():
    """Contoh menggunakan signal untuk IPC"""
    print("\n--- Contoh 4: Signal untuk IPC ---")
    
    reload_requested = False
    
    def handle_reload(signum, frame):
        nonlocal reload_requested
        reload_requested = True
        print("\n[IPC] Reload requested!")
    
    # Daftarkan handler
    signal.signal(signal.SIGUSR1, handle_reload)
    signal.signal(signal.SIGINT, signal_handler)
    
    print(f"PID: {getpid()}")
    print("Untuk trigger reload: kill -USR1 <PID>")
    
    config = {"version": 1}
    
    try:
        while True:
            if reload_requested:
                print("[IPC] Reloading config...")
                config["version"] += 1
                print(f"[IPC] Config updated: {config}")
                reload_requested = False
            
            time.sleep(1)
    except Exception:
        pass


from os import getpid


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    print("=" * 50)
    print("CONTOH SIGNAL HANDLING")
    print("=" * 50)
    
    # Pilih contoh yang ingin dijalankan
    print("\nPilih contoh:")
    print("1. Basic Signal Handler")
    print("2. Graceful Shutdown")
    print("3. Signal Logger")
    print("4. IPC dengan Signal")
    print("0. Keluar")
    
    choice = input("\nPilihan (0-4): ").strip()
    
    if choice == "1":
        contoh_basic_signal()
    elif choice == "2":
        contoh_graceful_shutdown()
    elif choice == "3":
        contoh_signal_logger()
    elif choice == "4":
        contoh_ipc_signal()
    else:
        print("Selesai!")
