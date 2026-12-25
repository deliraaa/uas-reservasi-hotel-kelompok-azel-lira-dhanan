import sqlite3
from hotel.exceptions import DataDuplikatError, DataDipakaiError, DataTidakDitemukanError
from hotel.models.kamar import TIPE_KAMAR
from hotel.repositories.base import Repository

SELECT = """SELECT k.*, NOT EXISTS (
    SELECT 1 FROM reservasi_kamar rk JOIN reservasi r ON r.id = rk.reservasi_id
    WHERE rk.nomor_kamar = k.nomor AND r.status = 'Aktif') AS tersedia
    FROM kamar k """

class KamarRepository(Repository):
    def _ke_objek(self, b):
        return TIPE_KAMAR[b["tipe"]](b["nomor"], b["harga"], bool(b["tersedia"]))

    def tambah(self, kamar):
        try:
            with self._conn:
                self._conn.execute("INSERT INTO kamar VALUES (?, ?, ?)",
                                   (kamar.nomor, kamar.tipe, kamar.harga))
        except sqlite3.IntegrityError as e:
            raise DataDuplikatError(f"Kamar {kamar.nomor} sudah ada") from e

    def semua(self):
        return [self._ke_objek(b) for b in self._conn.execute(SELECT + "ORDER BY k.nomor")]

    def cari(self, nomor):
        b = self._conn.execute(SELECT + "WHERE k.nomor = ?", (nomor,)).fetchone()
        if b is None:
            raise DataTidakDitemukanError(f"Kamar {nomor} tidak ditemukan")
        return self._ke_objek(b)

    def ubah(self, kamar):
        with self._conn:
            self._conn.execute("UPDATE kamar SET harga = ? WHERE nomor = ?",
                               (kamar.harga, kamar.nomor))

    def hapus(self, nomor):
        self.cari(nomor)
        try:
            with self._conn:
                self._conn.execute("DELETE FROM kamar WHERE nomor = ?", (nomor,))
        except sqlite3.IntegrityError as e:
            raise DataDipakaiError("Kamar punya riwayat reservasi") from e
            