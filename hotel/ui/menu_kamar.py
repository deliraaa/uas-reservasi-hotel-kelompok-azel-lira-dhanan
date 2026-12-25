from hotel.ui.tampilan import console, tanya, rupiah, tabel, jalankan_menu

def menu_kamar(service):
    def lihat():
        tabel("Daftar Kamar", ["No", "Tipe", "Harga", "Fasilitas", "Status"],
              [(k.nomor, k.tipe, rupiah(k.harga), ", ".join(k.fasilitas()),
                "Tersedia" if k.tersedia else "Terisi") for k in service.daftar()])

    def tambah():
        service.tambah(tanya("Nomor"), tanya("Tipe (Standard/Deluxe/Suite)").title(),
                       int(tanya("Harga per malam")))
        console.print("[green]Kamar ditambahkan[/]")

    def ubah():
        service.ubah_harga(tanya("Nomor"), int(tanya("Harga baru")))
        console.print("[green]Harga diubah[/]")

    def hapus():
        service.hapus(tanya("Nomor"))
        console.print("[green]Kamar dihapus[/]")

    jalankan_menu("Kamar", [("Lihat", lihat), ("Tambah", tambah),
                            ("Ubah harga", ubah), ("Hapus", hapus)])