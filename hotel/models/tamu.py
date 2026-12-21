from hotel.exceptions import DataTidakValidError

class Tamu:
    def __init__(self, id_tamu, nama, telepon):
        if not id_tamu.strip():
            raise DataTidakValidError("ID tamu tidak boleh kosong")
        self.__id = id_tamu.strip()
        self.nama = nama
        self.telepon = telepon

    @property
    def id(self): return self.__id
    @property
    def nama(self): return self.__nama
    @property
    def telepon(self): return self.__telepon

    @nama.setter
    def nama(self, nilai):
        if not nilai.strip():
            raise DataTidakValidError("Nama tidak boleh kosong")
        self.__nama = nilai.strip()

    @telepon.setter
    def telepon(self, nilai):
        if not self.validasi_telepon(nilai):
            raise DataTidakValidError("Telepon harus 10-13 digit angka")
        self.__telepon = nilai

    @staticmethod
    def validasi_telepon(nomor):
        return nomor.isdecimal() and 10 <= len(nomor) <= 13
