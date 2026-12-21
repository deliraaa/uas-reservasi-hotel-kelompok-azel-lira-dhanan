from datetime import date
from hotel.exceptions import ReservasiError, TanggalTidakValidError
from hotel.models.layanan import Tagihan

class Reservasi:
    def __init__(self, tamu_id, kamar, check_in, check_out,
                 status="Aktif", id_reservasi=None, layanan=()):
        """kamar: list berisi (nomor_kamar, harga_per_malam)."""
        if not kamar:
            raise ReservasiError("Minimal pesan satu kamar")
        if len({n for n, _ in kamar}) != len(kamar):
            raise ReservasiError("Kamar tidak boleh dipesan dua kali")
        self.__id = id_reservasi
        self.__tamu_id = tamu_id
        self.__kamar = list(kamar)
        self.__layanan = list(layanan)
        self.__status = status
        self.ubah_tanggal(check_in, check_out)

    @property
    def id(self): return self.__id
    @property
    def tamu_id(self): return self.__tamu_id
    @property
    def kamar(self): return list(self.__kamar)
    @property
    def check_in(self): return self.__check_in
    @property
    def check_out(self): return self.__check_out
    @property
    def status(self): return self.__status
    @property
    def lama_menginap(self): return (self.__check_out - self.__check_in).days

    @property
    def tagihan(self):
        biaya = sum(harga for _, harga in self.__kamar) * self.lama_menginap
        return Tagihan(biaya, self.__layanan)

    def ubah_tanggal(self, check_in: date, check_out: date):
        if check_out <= check_in:
            raise TanggalTidakValidError("Check-out harus setelah check-in")
        self.__check_in, self.__check_out = check_in, check_out

    def pastikan_aktif(self):
        if self.__status != "Aktif":
            raise ReservasiError(f"Reservasi sudah {self.__status.lower()}")

    def akhiri(self, status_baru):
        self.pastikan_aktif()
        self.__status = status_baru
