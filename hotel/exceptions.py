class HotelError(Exception):
    """Base custom exception sistem reservasi hotel."""

class DataTidakValidError(HotelError): pass
class DataTidakDitemukanError(HotelError): pass
class DataDuplikatError(HotelError): pass
class DataDipakaiError(HotelError): pass
class KamarTidakTersediaError(HotelError): pass
class TanggalTidakValidError(HotelError): pass
class ReservasiError(HotelError): pass
