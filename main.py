import sys
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from modules.subdomain import SubdomainScanner
from modules.portscanner import PortScanner
from core.database import DatabaseManager

console = Console()
db = DatabaseManager()

def print_banner():
    console.print("""
    [bold green]
       _         _       ____                       
      / \  _   _| |_ ___/ ___|  ___ ___  _ __   ___ 
     / _ \| | | | __/ _ \___ \ / __/ _ \| '_ \ / _ \\
    / ___ \ |_| | || (_) |__) | (_| (_) | |_) |  __/
   /_/   \_\__,_|\__\___/____/ \___\___/| .__/ \___|
                                        |_|         
    [/bold green]
    [italic white]Advanced Attack Surface Management Tool[/italic white]
    """)

def run_scan():
    """Fungsi untuk menjalankan Scan Baru"""
    target = Prompt.ask("[bold cyan]Masukkan Target Domain[/bold cyan]", default="scanme.nmap.org")

    # 1. Subdomain
    scanner = SubdomainScanner(target)
    with console.status(f"[bold yellow]Sedang mencari subdomain {target}...[/bold yellow]"):
        scanner.run()
    subdomains = scanner.get_results()
    
    if not subdomains:
        subdomains = [target]
    
    console.print(f"[+] Target terdeteksi: {len(subdomains)} hosts")

    # 2. Port Scan
    console.print(f"[bold yellow]Sedang scanning port...[/bold yellow]")
    port_scanner = PortScanner(subdomains)
    port_scanner.run()
    results = port_scanner.get_results()

    # 3. Save & Show
    if results:
        db.save_scan_results(target, results)
        
        table = Table(title=f"Hasil Scan Baru: {target}")
        table.add_column("Aset", style="cyan")
        table.add_column("Service", style="green")
        
        for item in results:
            table.add_row(item.split(" - ")[0], "OPEN")
        console.print(table)
        console.print("[bold green]Data berhasil disimpan ke database![/bold green]")
    else:
        console.print("[bold red]Tidak ada celah ditemukan.[/bold red]")

def show_history():
    """Fungsi untuk melihat Database"""
    history = db.get_history()
    
    if not history:
        console.print("[bold red]Belum ada riwayat scan.[/bold red]")
        return

    # Tampilkan Tabel History
    table = Table(title="Riwayat Scan")
    table.add_column("ID", style="magenta")
    table.add_column("Target", style="cyan")
    table.add_column("Waktu Scan", style="white")

    for row in history:
        # row = (id, target, date)
        table.add_row(str(row[0]), row[1], row[2])
    
    console.print(table)

    # Tanya user mau lihat detail yang mana
    choice = Prompt.ask("\n[bold yellow]Masukkan ID scan untuk lihat detail (atau 'x' untuk kembali)[/bold yellow]")
    
    if choice.lower() != 'x':
        details = db.get_scan_details(choice)
        if details:
            detail_table = Table(title=f"Detail Scan ID #{choice}")
            detail_table.add_column("Subdomain", style="blue")
            detail_table.add_column("Port", style="magenta")
            detail_table.add_column("Service", style="green")
            
            for d in details:
                # d = (subdomain, port, service, status)
                detail_table.add_row(d[0], str(d[1]), d[2])
            console.print(detail_table)
        else:
            console.print("[red]ID tidak ditemukan.[/red]")

def main():
    while True:
        print_banner()
        console.print("[1] [bold green]Start New Scan[/bold green]")
        console.print("[2] [bold blue]View Scan History[/bold blue]")
        console.print("[3] Exit")
        
        choice = Prompt.ask("Pilih menu", choices=["1", "2", "3"], default="1")

        if choice == "1":
            run_scan()
            input("\nTekan Enter untuk kembali ke menu...")
        elif choice == "2":
            show_history()
            input("\nTekan Enter untuk kembali ke menu...")
        elif choice == "3":
            console.print("Bye bye!")
            sys.exit()

if __name__ == "__main__":
    main()