import requests
from modules.base_module import BaseModule

class SubdomainScanner(BaseModule):
    def run(self):
        # Kita siapkan User-Agent agar tidak dianggap bot sembarangan
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        # --- SUMBER 1: CRT.SH ---
        print(f"[*] [Source 1] Mencoba crt.sh untuk: {self.target}...")
        url_crt = f"https://crt.sh/?q=%.{self.target}&output=json"
        
        found_domains = set()
        success = False

        try:
            response = requests.get(url_crt, headers=headers, timeout=20)
            if response.status_code == 200:
                data = response.json()
                for entry in data:
                    name_value = entry['name_value']
                    if "\n" in name_value:
                        subdomains = name_value.split("\n")
                        found_domains.update(subdomains)
                    else:
                        found_domains.add(name_value)
                success = True
                print(f"[+] Sukses mengambil dari crt.sh ({len(found_domains)} data)")
            else:
                print(f"[-] crt.sh gagal. Status: {response.status_code}")
        except Exception as e:
            print(f"[-] Error koneksi ke crt.sh: {e}")

        # --- SUMBER 2: HACKERTARGET (BACKUP) ---
        # Jalankan ini HANYA jika sumber 1 gagal atau hasilnya sedikit
        if not success or len(found_domains) == 0:
            print(f"[*] [Source 2] Mengalihkan ke Hackertarget API...")
            url_ht = f"https://api.hackertarget.com/hostsearch/?q={self.target}"
            
            try:
                response = requests.get(url_ht, headers=headers, timeout=20)
                if response.status_code == 200:
                    lines = response.text.split("\n")
                    for line in lines:
                        if "," in line:
                            # Format hackertarget: subdomain,ip
                            sub = line.split(",")[0]
                            found_domains.add(sub)
                    print(f"[+] Sukses mengambil dari Hackertarget.")
                else:
                    print(f"[-] Hackertarget juga sibuk/gagal.")
            except Exception as e:
                print(f"[-] Error koneksi ke Hackertarget: {e}")

        # Sorting dan simpan hasil
        self.results = sorted(list(found_domains))