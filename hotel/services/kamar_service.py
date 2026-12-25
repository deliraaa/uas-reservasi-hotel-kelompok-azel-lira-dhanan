from hotel.exceptions import DataTidakValidError
from hotel.models.kamar import TIPE_KAMAR

class KamarService:
    def __init__(self, repo):
        self._repo = repo

    def tambah(self, nomor, tipe, harga):
        if tipe not in TIPE_KAMAR:
            raise DataTidakValidError("Tipe harus Standard/Deluxe/Suite")
        self._repo.tambah(TIPE_KAMAR[tipe](nomor, harga))

    def daftar(self):
        return self._repo.semua()

    def ubah_harga(self, nomor, harga):
        kamar = self._repo.cari(nomor)
        kamar.harga = harga
        self._repo.ubah(kamar)

    def hapus(self, nomor):
        self._repo.hapus(nomor)
from hotel.exceptions import DataTidakValidError
from hotel.models.kamar import TIPE_KAMAR

class KamarService:
    def __init__(self, repo):
        self._repo = repo

    def tambah(self, nomor, tipe, harga):
        if tipe not in TIPE_KAMAR:
            raise DataTidakValidError("Tipe harus Standard/Deluxe/Suite")
        self._repo.tambah(TIPE_KAMAR[tipe](nomor, harga))

    def daftar(self):
        return self._repo.semua()

    def ubah_harga(self, nomor, harga):
        kamar = self._repo.cari(nomor)
        kamar.harga = harga
        self._repo.ubah(kamar)

    def hapus(self, nomor):
        self._repo.hapus(nomor)