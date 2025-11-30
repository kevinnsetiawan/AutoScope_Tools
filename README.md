# 🛡️ AutoScope - Automated Attack Surface Management (ASM)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Security](https://img.shields.io/badge/Focus-Reconnaissance-red?style=for-the-badge)

> **"You cannot protect what you cannot see."**

**AutoScope** adalah alat *Security Reconnaissance* otomatis berbasis Python yang dirancang untuk membantu *Penetration Tester* dan *Blue Team* memetakan aset digital sebuah organisasi. Alat ini menggabungkan teknik pencarian subdomain pasif dan pemindaian port aktif dengan manajemen database untuk memantau perubahan *attack surface*.

---

## 📸 Demo & Screenshots

![AutoScope CLI Running](https://via.placeholder.com/800x400?text=Silakan+Upload+Screenshot+Terminal+Anda+Disini)
*(Ganti link gambar di atas dengan link screenshot terminal Anda sendiri agar lebih profesional)*

---

## 🚀 Fitur Unggulan

* **🔍 Smart Subdomain Discovery:**
    * Menggunakan API publik (**crt.sh** & **Hackertarget**).
    * Dilengkapi sistem **Failover**: Jika satu sumber mati, otomatis beralih ke sumber cadangan.
    * *Anti-Bot Detection* bypass menggunakan User-Agent rotation.
* **⚡ High-Speed Port Scanning:**
    * Menggunakan **Multithreading** (`concurrent.futures`) untuk memindai puluhan port secara paralel.
    * Jauh lebih cepat daripada scanning sekuensial biasa.
* **💾 Database Persistence:**
    * Terintegrasi dengan **SQLite** untuk menyimpan riwayat scan secara otomatis.
    * Memungkinkan analisis historis (Review hasil scan lama).
* **📊 Interactive CLI Dashboard:**
    * Tampilan visual yang rapi, berwarna, dan mudah dibaca (powered by `Rich` library).

---

## 📂 Struktur Proyek (Modular Architecture)

Proyek ini dibangun menggunakan prinsip **Object-Oriented Programming (OOP)** agar mudah dikembangkan (*scalable*).

```text
AutoScope/
├── core/
│   ├── database.py       # Manajer koneksi SQLite dan query
├── modules/
│   ├── base_module.py    # Abstract Base Class (Template Module)
│   ├── subdomain.py      # Logika pencarian subdomain (API logic)
│   └── portscanner.py    # Logika scanning port (Socket & Threading)
├── data/                 # Tempat penyimpanan database (.db)
├── main.py               # Entry point & Menu Interface
├── requirements.txt      # Daftar library
└── README.md             # Dokumentasi

🛠️ Instalasi & Cara Pakai
Prasyarat
Python 3.x

Koneksi Internet

1. Clone Repository
Bash

git clone [https://github.com/kevinnsetiawan/AutoScope_Tools.git](https://github.com/kevinnsetiawan/AutoScope_Tools.git)
cd AutoScope_Tools
2. Install Dependencies
Disarankan menggunakan Virtual Environment:

Bash

# Buat venv (Windows)
python -m venv venv
.\venv\Scripts\activate

# Install Library
pip install -r requirements.txt
3. Jalankan Program
Bash

python main.py
4. Navigasi Menu
[1] Start New Scan: Masukkan target domain (contoh: scanme.nmap.org).

[2] View History: Melihat database aset yang pernah discan sebelumnya.

📝 Roadmap Pengembangan
Fitur yang direncanakan untuk versi selanjutnya:

[ ] Integrasi Nmap Scripting Engine (NSE) untuk deteksi kerentanan (CVE).

[ ] Export laporan ke format PDF/HTML.

[ ] Notifikasi via Telegram/Discord jika ditemukan aset baru.

[ ] Web Dashboard menggunakan Flask/Django.

⚠️ Disclaimer
Alat ini dibuat HANYA untuk tujuan edukasi, riset, dan pengujian keamanan pada sistem milik sendiri atau yang telah memberikan izin resmi (Ethical Hacking). Pengembang tidak bertanggung jawab atas penyalahgunaan alat ini untuk tindakan ilegal atau perusakan sistem orang lain.

<p align="center"> Dibuat dengan ❤️ dan ☕ oleh <b>Kevin Setiawan</b> </p>
