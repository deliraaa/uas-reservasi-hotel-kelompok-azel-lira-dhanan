import sqlite3
from rich.console import Console
from rich.table import Table
from hotel.exceptions import HotelError

console = Console()

def tanya(teks):
    return console.input(f"{teks}: ").strip()

def rupiah(nilai):
    return f"Rp{nilai:,.0f}"

def tabel(judul, kolom, baris):
    t = Table(title=judul)
    for k in kolom:
        t.add_column(k)
    for b in baris:
        t.add_row(*[str(x) for x in b])
    console.print(t)

def jalankan_menu(judul, aksi, keluar="Kembali"):
    """aksi: list berisi (label, fungsi)."""
    while True:
        console.print(f"\n[bold cyan]== {judul} ==[/]")
        for i, (label, _) in enumerate(aksi, 1):
            console.print(f"{i}. {label}")
        console.print(f"0. {keluar}")
        pilih = tanya("Pilih")
        if pilih == "0":
            return
        if not (pilih.isdecimal() and 1 <= int(pilih) <= len(aksi)):
            console.print("[red]Pilihan tidak ada[/]")
            continue
        try:
            aksi[int(pilih) - 1][1]()
        except HotelError as e:
            console.print(f"[red]Gagal: {e}[/]")
        except ValueError:
            console.print("[red]Format angka/tanggal salah[/]")
        except sqlite3.Error as e:
            console.print(f"[red]Error database: {e}[/]")
