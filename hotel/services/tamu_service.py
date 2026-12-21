from hotel.models.tamu import Tamu

class TamuService:
    def __init__(self, repo):
        self._repo = repo

    def tambah(self, id_tamu, nama, telepon):
        self._repo.tambah(Tamu(id_tamu, nama, telepon))

    def daftar(self):
        return self._repo.semua()

    def ubah(self, id_tamu, nama, telepon):
        tamu = self._repo.cari(id_tamu)
        tamu.nama = nama or tamu.nama
        tamu.telepon = telepon or tamu.telepon
        self._repo.ubah(tamu)

    def hapus(self, id_tamu):
        self._repo.hapus(id_tamu)
