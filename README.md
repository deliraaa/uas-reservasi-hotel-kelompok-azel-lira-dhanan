# Sistem Reservasi Hotel Bali Asri (TUI, Python OOP, SQLite)

## a. Deskripsi dan studi kasus
Aplikasi terminal untuk mengelola kamar (Standard, Deluxe, Suite), tamu, reservasi satu atau beberapa
kamar, layanan tambahan (laundry, room service), dan tagihan. Lanjutan proyek UTS dengan database.

## b. Class, tanggung jawab, dan hubungan
| Class | Tanggung jawab |
|---|---|
| Kamar (abstrak), KamarStandard, KamarDeluxe, KamarSuite | Data, harga, fasilitas kamar |
| Tamu | Data tamu dan validasi |
| LayananTambahan (abstrak), Laundry, RoomService | Biaya layanan |
| Reservasi, Tagihan | Aturan reservasi dan perhitungan total |
| Repository (abstrak), Kamar/Tamu/ReservasiRepository | Query SQL |
| KamarService, TamuService, ReservasiService | Aturan bisnis |
| HotelError dan turunannya | Custom exception |

```mermaid
classDiagram
    Kamar <|-- KamarStandard
    KamarStandard <|-- KamarDeluxe
    KamarDeluxe <|-- KamarSuite
    LayananTambahan <|-- Laundry
    LayananTambahan <|-- RoomService
    Repository <|-- KamarRepository
    Repository <|-- TamuRepository
    Repository <|-- ReservasiRepository
    Tamu "1" --> "*" Reservasi : membuat
    Reservasi "1" --> "1..*" Kamar : memesan
    class Tamu {
        -id
        -nama
        -telepon
        +validasi_telepon(nomor)$
    }
    class Reservasi {
        -id
        -tamu_id
        -kamar
        -layanan
        -check_in
        -check_out
        -status
        +lama_menginap
        +tagihan
        +ubah_tanggal(check_in, check_out)
        +pastikan_aktif()
        +akhiri(status_baru)
    }
    Reservasi ..> Tagihan
    Tagihan o-- LayananTambahan
    KamarService --> KamarRepository
    TamuService --> TamuRepository
    ReservasiService --> ReservasiRepository
    ReservasiService --> KamarRepository
    ReservasiService --> TamuRepository
```

Penerapan OOP: encapsulation (atribut private/protected + property), inheritance (hierarki di atas),
polymorphism (`fasilitas()`, `keterangan()`, method CRUD), abstraksi (`ABC` + `@abstractmethod`).

## c. Struktur database
| Tabel | Kolom | Relasi |
|---|---|---|
| kamar | nomor (PK), tipe, harga | |
| tamu | id (PK), nama, telepon | |
| reservasi | id (PK), tamu_id, check_in, check_out, status | tamu_id ke tamu |
| reservasi_kamar | reservasi_id, nomor_kamar, harga (PK gabungan reservasi_id + nomor_kamar) | ke reservasi dan kamar |
| layanan | id (PK), reservasi_id, jenis, nama, biaya_satuan, jumlah | ke reservasi |

Harga kamar disalin ke `reservasi_kamar` saat reservasi dibuat, sehingga perubahan harga kamar
tidak mengubah tagihan yang sudah ada.

## d. Fitur
| Menu | Fitur |
|---|---|
| Kamar | Lihat daftar dan status, tambah, ubah harga, hapus |
| Tamu | Lihat daftar, tambah, ubah, hapus |
| Reservasi | Buat reservasi (satu atau beberapa kamar), lihat, ubah tanggal, batalkan, check-out, hapus |
| Layanan dan tagihan | Tambah laundry atau room service, lihat rincian dan total tagihan |

Semua input diperiksa. Kesalahan ditampilkan sebagai pesan, bukan membuat program berhenti.

**Menu utama**

![Menu utama](docs/menu.png)

**Kamar**

![Kamar](docs/kamar.png)

**Tamu**

![Tamu](docs/tamu.png)

**Reservasi**

![Reservasi](docs/reservasi.png)

**Tagihan**

![Tagihan](docs/tagihan.png)

## e. Pembagian tugas
Setiap anggota memegang satu fitur dari model sampai menu (model, repository, service, UI).
Bagian umum yang dipakai bersama dikerjakan oleh satu orang.

| Anggota | Fitur | File | Konsep OOP yang dijelaskan |
|---|---|---|---|
| Azalea Vidya Kirana (2501010014) | Tamu, layanan tambahan, tagihan | `models/tamu.py`, `models/layanan.py`, `repositories/tamu_repo.py`, `services/tamu_service.py`, `ui/menu_tamu.py` | Encapsulation + validasi setter, ABC `LayananTambahan`, polymorphism `keterangan()`, komposisi `Tagihan` |
| I Made Dhananjaya (2501010033) | Kamar | `models/kamar.py`, `repositories/kamar_repo.py`, `services/kamar_service.py`, `ui/menu_kamar.py` | ABC `Kamar`, inheritance 3 tipe, overriding `fasilitas()`, factory `TIPE_KAMAR` |
| Candra Made Lintang Rakaheni (2501010011) | Reservasi dan fondasi aplikasi | `models/reservasi.py`, `repositories/reservasi_repo.py`, `repositories/base.py`, `services/reservasi_service.py`, `ui/menu_reservasi.py`, `ui/tampilan.py`, `database.py`, `exceptions.py`, `main.py` | ABC `Repository`, custom exception, transaksi database, aturan bisnis reservasi |

Catatan: nama di riwayat commit berbeda dari nama GitHub-nya. Azalea (`xv4a`, `zel`),
Candra (`Lintang.Liraa`, `deliraaa`), Dhananjaya (`imadedhanan24`).

## f. Instalasi dan menjalankan
```bash
git clone https://github.com/deliraaa/uas-reservasi-hotel-kelompok-azel-lira-dhanan.git
cd uas-reservasi-hotel-kelompok-azel-lira-dhanan
python -m venv .venv
.venv\Scripts\activate        # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python main.py
```
File database `hotel.db` dibuat otomatis saat program pertama kali dijalankan.