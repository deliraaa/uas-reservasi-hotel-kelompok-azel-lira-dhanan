from abc import ABC, abstractmethod
from hotel.exceptions import DataTidakValidError

class LayananTambahan(ABC):
    def __init__(self, nama, biaya_satuan, jumlah):
        if not nama.strip() or biaya_satuan <= 0 or not 0 < jumlah <= 1000:
            raise DataTidakValidError("Nama wajib diisi, biaya > 0, jumlah 0-1000")
        self._nama = nama.strip()
        self._biaya_satuan = biaya_satuan
        self._jumlah = jumlah

    @property
    def nama(self): return self._nama
    @property
    def biaya_satuan(self): return self._biaya_satuan
    @property
    def jumlah(self): return self._jumlah

    def hitung_biaya(self):
        return round(self._biaya_satuan * self._jumlah)

    @property
    @abstractmethod
    def jenis(self): ...

    @abstractmethod
    def keterangan(self): ...

class Laundry(LayananTambahan):
    BIAYA_PER_KG = 15000

    def __init__(self, berat_kg):
        super().__init__("Laundry", self.BIAYA_PER_KG, berat_kg)

    @property
    def jenis(self): return "Laundry"
    def keterangan(self): return f"Laundry {self._jumlah:g} kg"

class RoomService(LayananTambahan):
    @property
    def jenis(self): return "RoomService"
    def keterangan(self): return f"Room Service {self._nama} x{self._jumlah:g}"

class Tagihan:
    def __init__(self, biaya_kamar, daftar_layanan):
        self.__biaya_kamar = biaya_kamar
        self.__layanan = list(daftar_layanan)

    @property
    def biaya_kamar(self): return self.__biaya_kamar

    def rincian(self):
        return [("Biaya kamar", self.__biaya_kamar)] + [
            (l.keterangan(), l.hitung_biaya()) for l in self.__layanan]

    def hitung_total(self):
        return sum(biaya for _, biaya in self.rincian())
