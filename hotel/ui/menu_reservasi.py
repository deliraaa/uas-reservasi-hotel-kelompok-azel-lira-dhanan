from datetime import date
from hotel.models.layanan import Laundry, RoomService
from hotel.ui.tampilan import console, tanya, rupiah, tabel, jalankan_menu

def tanya_id():
    return int(tanya("ID reservasi"))

def tanya_tanggal(teks):
    return date.fromisoformat(tanya(f"{teks} (YYYY-MM-DD)"))

def menu_reservasi(service):
    def buat():
        tamu = tanya("ID tamu")
        nomor = [n.strip() for n in tanya("Nomor kamar (pisahkan koma)").split(",")]
        baru = service.buat(tamu, nomor, tanya_tanggal("Check-in"),
                            tanya_tanggal("Check-out"))
        console.print(f"[green]Reservasi dibuat, ID {baru}[/]")

    def lihat():
        tabel("Daftar Reservasi",
              ["ID", "Tamu", "Kamar", "Check-in", "Check-out", "Status"],
              [(r.id, r.tamu_id, ", ".join(n for n, _ in r.kamar),
                r.check_in, r.check_out, r.status) for r in service.daftar()])

    def tagihan():
        r = service.detail(tanya_id())
        baris = [(ket, rupiah(biaya)) for ket, biaya in r.tagihan.rincian()]
        baris.append(("TOTAL", rupiah(r.tagihan.hitung_total())))
        tabel(f"Tagihan #{r.id} ({r.lama_menginap} malam)", ["Rincian", "Biaya"], baris)

    def ubah():
        service.ubah_tanggal(tanya_id(), tanya_tanggal("Check-in baru"),
                             tanya_tanggal("Check-out baru"))
        console.print("[green]Tanggal diubah[/]")

    def layanan():
        id_reservasi = tanya_id()
        jenis = tanya("1 = Laundry, 2 = Room Service")
        if jenis == "1":
            item = Laundry(float(tanya("Berat (kg)")))
        elif jenis == "2":
            item = RoomService(tanya("Menu"), int(tanya("Harga")), int(tanya("Porsi")))
        else:
            raise ValueError
        service.tambah_layanan(id_reservasi, item)
        console.print("[green]Layanan ditambahkan[/]")

    def batalkan():
        service.akhiri(tanya_id(), "Dibatalkan")
        console.print("[green]Reservasi dibatalkan[/]")

    def selesai():
        service.akhiri(tanya_id(), "Selesai")
        console.print("[green]Check-out selesai[/]")

    def hapus():
        service.hapus(tanya_id())
        console.print("[green]Reservasi dihapus[/]")

    jalankan_menu("Reservasi", [
        ("Buat", buat), ("Lihat", lihat), ("Tagihan", tagihan),
        ("Ubah tanggal", ubah), ("Tambah layanan", layanan),
        ("Batalkan", batalkan), ("Check-out", selesai), ("Hapus", hapus)])
