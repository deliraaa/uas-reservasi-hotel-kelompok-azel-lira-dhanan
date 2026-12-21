from abc import ABC, abstractmethod

class Repository(ABC):
    """Kontrak CRUD yang wajib dipenuhi semua repository."""
    def __init__(self, conn):
        self._conn = conn

    @abstractmethod
    def tambah(self, objek): ...
    @abstractmethod
    def semua(self): ...
    @abstractmethod
    def cari(self, kunci): ...
    @abstractmethod
    def ubah(self, objek): ...
    @abstractmethod
    def hapus(self, kunci): ...
