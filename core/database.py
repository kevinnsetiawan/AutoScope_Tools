import sqlite3
import datetime
from pathlib import Path

class DatabaseManager:
    def __init__(self, db_name="autoscope.db"):
        self.db_path = Path("data") / db_name
        if not self.db_path.parent.exists():
            self.db_path.parent.mkdir()
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scan_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_domain TEXT,
                scan_date TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS assets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                scan_id INTEGER,
                subdomain TEXT,
                port INTEGER,
                service TEXT,
                status TEXT,
                FOREIGN KEY(scan_id) REFERENCES scan_history(id)
            )
        ''')
        conn.commit()
        conn.close()

    def save_scan_results(self, target, results):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        date_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("INSERT INTO scan_history (target_domain, scan_date) VALUES (?, ?)", (target, date_now))
        scan_id = cursor.lastrowid
        
        count = 0
        for item in results:
            try:
                parts = item.split(" - ") # "host:port (service)" - "OPEN"
                status = parts[1]
                detail = parts[0] 
                
                host_part = detail.split(":")[0]
                rest = detail.split(":")[1] 
                port = int(rest.split(" ")[0])
                service = rest.split("(")[1].replace(")", "")
                
                cursor.execute('''
                    INSERT INTO assets (scan_id, subdomain, port, service, status)
                    VALUES (?, ?, ?, ?, ?)
                ''', (scan_id, host_part, port, service, status))
                count += 1
            except:
                continue

        conn.commit()
        conn.close()
        return count

    # --- FITUR BARU: MENGAMBIL DATA ---
    def get_history(self):
        """Mengambil daftar riwayat scan"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM scan_history ORDER BY id DESC")
        data = cursor.fetchall()
        conn.close()
        return data

    def get_scan_details(self, scan_id):
        """Mengambil detail aset dari ID scan tertentu"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT subdomain, port, service, status FROM assets WHERE scan_id = ?", (scan_id,))
        data = cursor.fetchall()
        conn.close()
        return data