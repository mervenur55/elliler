from .base import TemelParsel
class ParselDeposu:
    def __init__(self):
        self._parseller={}
    @staticmethod
    def _numara_dogrula(parsel_no):
        if not isinstance(parsel_no,str) or not parsel_no.strip():
            raise ValueError("Parsel numarası boş olamaz.")
    def ekle(self,parsel):
        if not isinstance(parsel,TemelParsel):
            raise ValueError("Yalnızca parsel kaydı eklenebilir.")
        self._numara_dogrula(parsel.parsel_no)
        if parsel.parsel_no in self._parseller:
            raise ValueError(f"Bu parsel numarası zaten kayıtlı:{parsel.parsel_no}")
        self._parseller[parsel.parsel_no]=parsel
    def numaraya_gore_bul(self,parsel_no):
        self._numara_dogrula(parsel_no)
        if parsel_no not in self._parseller:
            raise ValueError(f"Parsel bulunamadı:{parsel_no}")
        return self._parseller[parsel_no]
    def sil(self,parsel_no):
        self.numaraya_gore_bul(parsel_no)
        del self._parseller[parsel_no]
    def tumunu_getir(self):
        return list(self._parseller.values())
    def duruma_gore_filtrele(self,durum):
        if durum not in TemelParsel.gecerli_durumlar:
            raise ValueError(f"Geçersiz durum:{durum}")
        return [parsel for parsel in self._parseller.values() if parsel.durum ==durum]
    def toprak_turune_gore_filtrele(self,toprak_turu):
        return [parsel for parsel in self._parseller.values() if parsel.toprak_turu == toprak_turu]
