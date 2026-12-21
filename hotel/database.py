import sqlite3

SKEMA = """
CREATE TABLE IF NOT EXISTS kamar (
    nomor TEXT PRIMARY KEY,
    tipe TEXT NOT NULL,
    harga INTEGER NOT NULL CHECK (harga > 0));
CREATE TABLE IF NOT EXISTS tamu (
    id TEXT PRIMARY KEY,
    nama TEXT NOT NULL,
    telepon TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS reservasi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tamu_id TEXT NOT NULL REFERENCES tamu(id),
    check_in TEXT NOT NULL,
    check_out TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Aktif');
CREATE TABLE IF NOT EXISTS reservasi_kamar (
    reservasi_id INTEGER NOT NULL REFERENCES reservasi(id) ON DELETE CASCADE,
    nomor_kamar TEXT NOT NULL REFERENCES kamar(nomor),
    harga INTEGER NOT NULL,
    PRIMARY KEY (reservasi_id, nomor_kamar));
CREATE TABLE IF NOT EXISTS layanan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reservasi_id INTEGER NOT NULL REFERENCES reservasi(id) ON DELETE CASCADE,
    jenis TEXT NOT NULL,
    nama TEXT NOT NULL,
    biaya_satuan INTEGER NOT NULL,
    jumlah REAL NOT NULL);
"""

def buka_koneksi(path="hotel.db"):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SKEMA)
    return conn
