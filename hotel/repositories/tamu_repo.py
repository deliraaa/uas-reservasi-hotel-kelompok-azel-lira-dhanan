import sqlite3
from hotel.exceptions import DataDuplikatError, DataDipakaiError, DataTidakDitemukanError
from hotel.models.tamu import Tamu
from hotel.repositories.base import Repository

class TamuRepository(Repository):
    def tambah(self, t):
        try:
            with self._conn:
                self._conn.execute("INSERT INTO tamu VALUES (?, ?, ?)",
                                   (t.id, t.nama, t.telepon))
        except sqlite3.IntegrityError as e:
            raise DataDuplikatError(f"ID {t.id} sudah dipakai") from e

    def semua(self):
        return [Tamu(*b) for b in self._conn.execute("SELECT * FROM tamu ORDER BY id")]

    def cari(self, id_tamu):
        b = self._conn.execute("SELECT * FROM tamu WHERE id = ?", (id_tamu,)).fetchone()
        if b is None:
            raise DataTidakDitemukanError(f"Tamu {id_tamu} tidak ditemukan")
        return Tamu(*b)

    def ubah(self, t):
        with self._conn:
            self._conn.execute("UPDATE tamu SET nama = ?, telepon = ? WHERE id = ?",
                               (t.nama, t.telepon, t.id))

    def hapus(self, id_tamu):
        self.cari(id_tamu)
        try:
            with self._conn:
                self._conn.execute("DELETE FROM tamu WHERE id = ?", (id_tamu,))
        except sqlite3.IntegrityError as e:
            raise DataDipakaiError("Tamu punya riwayat reservasi") from e
