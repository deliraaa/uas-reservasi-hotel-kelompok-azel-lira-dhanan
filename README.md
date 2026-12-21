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
| reservasi_kamar | reservasi_id, nomor_kamar, harga | ke reservasi dan kamar |
| layanan | id (PK), reservasi_id, jenis, nama, biaya_satuan, jumlah | ke reservasi |

## d. Fitur
- CRUD kamar dan tamu
- CRUD reservasi, batalkan, check-out
- Tambah layanan dan lihat tagihan

Tangkapan layar (simpan di folder `docs/` dengan nama berikut):

![Menu utama](docs/menu.png)
![Kamar](docs/kamar.png)
![Tamu](docs/tamu.png)
![Reservasi](docs/reservasi.png)
![Tagihan](docs/tagihan.png)

## e. Pembagian tugas
| Nama | NIM | Bagian |
|---|---|---|
| Candra Made Lintang Rakaheni | 2501010011 | Reservasi, program utama, database, exception, Repository dasar, tampilan, README |
| Azalea Vidya Kirana | 2501010014 | Tamu, layanan tambahan, tagihan |
| I Made Dhananjaya | 2501010033 | Modul Kamar |

## f. Instalasi dan menjalankan
```bash
git clone https://github.com/deliraaa/uas-reservasi-hotel-kelompok-azel-lira-dhanan.git
cd uas-reservasi-hotel-kelompok-azel-lira-dhanan
python -m venv .venv
.venv\Scripts\activate        # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python main.py
```