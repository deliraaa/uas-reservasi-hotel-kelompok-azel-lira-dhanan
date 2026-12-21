from hotel.ui.tampilan import console, tanya, tabel, jalankan_menu

def menu_tamu(service):
    def lihat():
        tabel("Daftar Tamu", ["ID", "Nama", "Telepon"],
              [(t.id, t.nama, t.telepon) for t in service.daftar()])

    def tambah():
        service.tambah(tanya("ID"), tanya("Nama"), tanya("Telepon"))
        console.print("[green]Tamu ditambahkan[/]")

    def ubah():
        service.ubah(tanya("ID"), tanya("Nama baru (Enter = tetap)"),
                     tanya("Telepon baru (Enter = tetap)"))
        console.print("[green]Tamu diubah[/]")

    def hapus():
        service.hapus(tanya("ID"))
        console.print("[green]Tamu dihapus[/]")

    jalankan_menu("Tamu", [("Lihat", lihat), ("Tambah", tambah),
                           ("Ubah", ubah), ("Hapus", hapus)])
