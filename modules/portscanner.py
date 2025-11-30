# Lokasi: modules/portscanner.py
import socket
from concurrent.futures import ThreadPoolExecutor
from modules.base_module import BaseModule

class PortScanner(BaseModule):
    def run(self):
        # Jika targetnya list (banyak subdomain), scan satu per satu
        if isinstance(self.target, list):
            for domain in self.target:
                self.scan_target(domain)
        else:
            self.scan_target(self.target)

    def scan_target(self, target_host):
        # Abaikan wildcard (*) karena tidak bisa di-scan
        if "*" in target_host:
            return

        print(f"[*] Scanning Port pada: {target_host}...")
        
        # Daftar Port Paling Sering Diserang (Top Ports)
        # Port 80/443 (Web), 22 (SSH), 21 (FTP), 3306 (MySQL), 8080 (Web App)
        ports_to_scan = [21, 22, 23, 25, 53, 80, 110, 443, 445, 3306, 3389, 8080, 8443]
        
        # Multithreading: Menjalankan 10 "pekerja" sekaligus
        with ThreadPoolExecutor(max_workers=10) as executor:
            for port in ports_to_scan:
                executor.submit(self.check_port, target_host, port)

    def check_port(self, host, port):
        try:
            # Membuat socket object
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1) # Jangan tunggu lama-lama (1 detik cukup)
            
            # Coba ketuk pintunya (connect)
            result = s.connect_ex((host, port))
            
            if result == 0:
                # Jika 0 artinya TERBUKA (Open)
                service_name = self.get_service_name(port)
                # Format string ini PENTING agar bisa dibaca database nanti
                info = f"{host}:{port} ({service_name}) - OPEN"
                print(f"    [+] DITEMUKAN: {info}")
                self.results.append(info)
            
            s.close()
        except:
            pass

    def get_service_name(self, port):
        # Kamus kecil untuk nama service
        common_ports = {
            21: "FTP", 22: "SSH", 80: "HTTP", 443: "HTTPS", 
            3306: "MySQL", 8080: "HTTP-Proxy", 3389: "RDP"
        }
        return common_ports.get(port, "Unknown")