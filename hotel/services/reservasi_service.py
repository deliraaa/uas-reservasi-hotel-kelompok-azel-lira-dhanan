from hotel.exceptions import KamarTidakTersediaError, ReservasiError
from hotel.models.reservasi import Reservasi

class ReservasiService:
    def __init__(self, repo, kamar_repo, tamu_repo):
        self._repo = repo
        self._kamar_repo = kamar_repo
        self._tamu_repo = tamu_repo

    def buat(self, tamu_id, daftar_nomor, check_in, check_out):
        self._tamu_repo.cari(tamu_id)
        kamar = [self._kamar_repo.cari(n) for n in daftar_nomor]
        for k in kamar:
            if not k.tersedia:
                raise KamarTidakTersediaError(f"Kamar {k.nomor} sedang terisi")
        return self._repo.tambah(Reservasi(
            tamu_id, [(k.nomor, k.harga) for k in kamar], check_in, check_out))

    def daftar(self):
        return self._repo.semua()

    def detail(self, id_reservasi):
        return self._repo.cari(id_reservasi)

    def ubah_tanggal(self, id_reservasi, check_in, check_out):
        r = self._repo.cari(id_reservasi)
        r.pastikan_aktif()
        r.ubah_tanggal(check_in, check_out)
        self._repo.ubah(r)

    def akhiri(self, id_reservasi, status):
        r = self._repo.cari(id_reservasi)
        r.akhiri(status)
        self._repo.ubah(r)

    def tambah_layanan(self, id_reservasi, layanan):
        self._repo.cari(id_reservasi).pastikan_aktif()
        self._repo.tambah_layanan(id_reservasi, layanan)

    def hapus(self, id_reservasi):
        if self._repo.cari(id_reservasi).status == "Aktif":
            raise ReservasiError("Batalkan atau selesaikan dulu sebelum dihapus")
        self._repo.hapus(id_reservasi)
