from abc import ABC, abstractmethod
from hotel.exceptions import DataTidakValidError

class Kamar(ABC):
    def __init__(self, nomor, harga, tersedia=True):
        if not nomor.strip():
            raise DataTidakValidError("Nomor kamar tidak boleh kosong")
        self.__nomor = nomor.strip()
        self.harga = harga          # lewat setter
        self.__tersedia = tersedia

    @property
    def nomor(self): return self.__nomor
    @property
    def tersedia(self): return self.__tersedia
    @property
    def harga(self): return self._harga

    @harga.setter
    def harga(self, nilai):
        if nilai <= 0:
            raise DataTidakValidError("Harga harus lebih dari 0")
        self._harga = nilai

    @property
    @abstractmethod
    def tipe(self): ...

    @abstractmethod
    def fasilitas(self): ...

class KamarStandard(Kamar):
    @property
    def tipe(self): return "Standard"
    def fasilitas(self): return ["AC", "TV", "Kamar mandi"]

class KamarDeluxe(KamarStandard):
    @property
    def tipe(self): return "Deluxe"
    def fasilitas(self): return super().fasilitas() + ["Balkon", "Kulkas mini"]

class KamarSuite(KamarDeluxe):
    @property
    def tipe(self): return "Suite"
    def fasilitas(self): return super().fasilitas() + ["Ruang tamu", "Bathtub"]

TIPE_KAMAR = {"Standard": KamarStandard, "Deluxe": KamarDeluxe, "Suite": KamarSuite}
