from datetime import date
from hotel.exceptions import DataTidakDitemukanError
from hotel.models.layanan import Laundry, RoomService
from hotel.models.reservasi import Reservasi
from hotel.repositories.base import Repository

class ReservasiRepository(Repository):
    def tambah(self, r):
        with self._conn:     # satu transaksi: semua tersimpan atau batal
            cur = self._conn.execute(
                "INSERT INTO reservasi (tamu_id, check_in, check_out, status) "
                "VALUES (?, ?, ?, ?)",
                (r.tamu_id, r.check_in.isoformat(), r.check_out.isoformat(), r.status))
            self._conn.executemany(
                "INSERT INTO reservasi_kamar VALUES (?, ?, ?)",
                [(cur.lastrowid, nomor, harga) for nomor, harga in r.kamar])
        return cur.lastrowid

    def _layanan(self, id_reservasi):
        hasil = []
        for b in self._conn.execute(
                "SELECT * FROM layanan WHERE reservasi_id = ?", (id_reservasi,)):
            if b["jenis"] == "Laundry":
                hasil.append(Laundry(b["jumlah"]))
            else:
                hasil.append(RoomService(b["nama"], b["biaya_satuan"], b["jumlah"]))
        return hasil

    def cari(self, id_reservasi):
        b = self._conn.execute("SELECT * FROM reservasi WHERE id = ?",
                               (id_reservasi,)).fetchone()
        if b is None:
            raise DataTidakDitemukanError(f"Reservasi {id_reservasi} tidak ditemukan")
        kamar = [tuple(k) for k in self._conn.execute(
            "SELECT nomor_kamar, harga FROM reservasi_kamar WHERE reservasi_id = ?",
            (id_reservasi,))]
        return Reservasi(b["tamu_id"], kamar, date.fromisoformat(b["check_in"]),
                         date.fromisoformat(b["check_out"]), b["status"],
                         b["id"], self._layanan(id_reservasi))

    def semua(self):
        baris = self._conn.execute("SELECT id FROM reservasi ORDER BY id").fetchall()
        return [self.cari(b["id"]) for b in baris]

    def ubah(self, r):
        with self._conn:
            self._conn.execute(
                "UPDATE reservasi SET check_in = ?, check_out = ?, status = ? WHERE id = ?",
                (r.check_in.isoformat(), r.check_out.isoformat(), r.status, r.id))

    def hapus(self, id_reservasi):
        with self._conn:
            self._conn.execute("DELETE FROM reservasi WHERE id = ?", (id_reservasi,))

    def tambah_layanan(self, id_reservasi, l):
        with self._conn:
            self._conn.execute(
                "INSERT INTO layanan (reservasi_id, jenis, nama, biaya_satuan, jumlah) "
                "VALUES (?, ?, ?, ?, ?)",
                (id_reservasi, l.jenis, l.nama, l.biaya_satuan, l.jumlah))
