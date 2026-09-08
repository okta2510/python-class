#!/usr/bin/env python3
"""
Contoh Observer Pattern untuk Reactive Listening
"""

class EventEmitter:
    """Kelas untuk memancarkan dan mendengarkan event"""
    
    def __init__(self):
        self._listeners = {}
    
    def on(self, event_name, callback):
        """
        Daftarkan fungsi yang akan dipanggil saat event terjadi
        
        Parameters:
            event_name (str): Nama event
            callback (function): Fungsi yang akan dipanggil
        """
        if event_name not in self._listeners:
            self._listeners[event_name] = []
        self._listeners[event_name].append(callback)
        print(f"[+] Listener '{event_name}' didaftarkan: {callback.__name__}")
    
    def off(self, event_name, callback):
        """Hapus listener"""
        if event_name in self._listeners:
            self._listeners[event_name].remove(callback)
            print(f"[-] Listener '{event_name}' dihapus: {callback.__name__}")
    
    def emit(self, event_name, data=None):
        """
        Pancarkan event ke semua listener
        
        Parameters:
            event_name (str): Nama event
            data: Data yang akan dikirim ke listener
        """
        print(f"\n[*] Event '{event_name}' dipancarkan dengan data: {data}")
        if event_name in self._listeners:
            for callback in self._listeners[event_name]:
                callback(data)
        else:
            print(f"    Tidak ada listener untuk '{event_name}'")


# ============================================================
# CONTOH PENGGUNAAN
# ============================================================

if __name__ == "__main__":
    print("=" * 50)
    print("CONTOH OBSERVER PATTERN")
    print("=" * 50)
    
    # Buat event emitter
    sensor = EventEmitter()
    
    # Definisikan callback functions
    def log_data(data):
        """Simpan data ke log"""
        print(f"    [LOG] Data tersimpan: {data}")
    
    def alert_high(data):
        """Alert jika suhu tinggi"""
        if data and data.get("suhu", 0) > 30:
            print(f"    [ALERT] Suhu tinggi! {data['suhu']}°C")
    
    def display(data):
        """Tampilkan data ke layar"""
        if data:
            print(f"    [DISPLAY] Suhu: {data.get('suhu', '-')}°C, "
                  f"Kelembaban: {data.get('kelembaban', '-')}%")
    
    # Daftarkan listeners
    print("\n--- Mendaftarkan Listeners ---")
    sensor.on("data_sensor", log_data)
    sensor.on("data_sensor", alert_high)
    sensor.on("data_sensor", display)
    
    # Simulasi data masuk (tanpa polling!)
    print("\n--- Simulasi Data Sensor ---")
    
    # Data 1: Normal
    sensor.emit("data_sensor", {"suhu": 25, "kelembaban": 60})
    
    # Data 2: Suhu tinggi
    sensor.emit("data_sensor", {"suhu": 35, "kelembaban": 45})
    
    # Data 3: Suhu normal lagi
    sensor.emit("data_sensor", {"suhu": 28, "kelembaban": 55})
    
    # --------------------------------------------------------
    # CONTOH LAIN: Event Sederhana
    # --------------------------------------------------------
    print("\n" + "=" * 50)
    print("CONTOH EVENT SIMPLE")
    print("=" * 50)
    
    app = EventEmitter()
    
    def on_login(user):
        print(f"    [LOGIN] Selamat datang, {user}!")
    
    def on_logout(user):
        print(f"    [LOGOUT] Sampai jumpa, {user}!")
    
    def log_activity(activity):
        print(f"    [LOG] Aktivitas: {activity}")
    
    # Daftarkan listeners
    app.on("login", on_login)
    app.on("login", log_activity)
    app.on("logout", on_logout)
    app.on("logout", log_activity)
    
    # Simulasi
    print("\n--- Simulasi User Activity ---")
    app.emit("login", "Budi")
    app.emit("logout", "Budi")
    
    print("\n" + "=" * 50)
    print("SELESAI!")
    print("=" * 50)
