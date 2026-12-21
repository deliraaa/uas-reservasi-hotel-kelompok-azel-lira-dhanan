from hotel.database import buka_koneksi
from hotel.repositories.kamar_repo import KamarRepository
from hotel.repositories.tamu_repo import TamuRepository
from hotel.repositories.reservasi_repo import ReservasiRepository
from hotel.services.kamar_service import KamarService
from hotel.services.tamu_service import TamuService
from hotel.services.reservasi_service import ReservasiService
from hotel.ui.menu_kamar import menu_kamar
from hotel.ui.menu_tamu import menu_tamu
from hotel.ui.menu_reservasi import menu_reservasi
from hotel.ui.tampilan import console, jalankan_menu

def main():
    conn = buka_koneksi()
    kamar_repo, tamu_repo = KamarRepository(conn), TamuRepository(conn)
    kamar = KamarService(kamar_repo)
    tamu = TamuService(tamu_repo)
    reservasi = ReservasiService(ReservasiRepository(conn), kamar_repo, tamu_repo)
    try:
        jalankan_menu("Hotel Bali Asri", [
            ("Kamar", lambda: menu_kamar(kamar)),
            ("Tamu", lambda: menu_tamu(tamu)),
            ("Reservasi", lambda: menu_reservasi(reservasi))], keluar="Keluar")
    except (KeyboardInterrupt, EOFError):
        console.print()
    finally:
        conn.close()
        console.print("Sampai jumpa!")

if __name__ == "__main__":
    main()
