from abc import ABC, abstractmethod
class TemelParsel(ABC):
    gecerli_durumlar=("empty","ekili","buyuyor","hasada_hazir")
    durum_etiketleri={
        "empty":"Boş",
        "ekili":"Ekili",
        "buyuyor":"Büyüyor",
        "hasada_hazir":"Hasada hazır",
    }
    def __init__(self,parsel_no,ad,alan_dekar,toprak_turu):
        self._parsel_no=parsel_no
        self._ad=ad
        self.alan_dekar=alan_dekar
        self._toprak_turu=toprak_turu
        self._urun_adi=None
        self.durum="empty"
    @property
    def parsel_no(self):
        return self._parsel_no
    @property
    def ad(self):
        return self._ad
    @property
    def toprak_turu(self):
        return self._toprak_turu
    @property
    def urun_adi(self):
        return self._urun_adi
    @property
    def alan_dekar(self):
        return self._alan_dekar
    @alan_dekar.setter
    def alan_dekar(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("parsel alanı bir sayı olmalıdır.")
        if not 0<deger<float("inf"):
            raise ValueError("parsel alanı pozitif ve sonlu olmalıdır.")
        self._alan_dekar=deger
    @property
    def durum(self):  
        return self._durum
    @durum.setter
    def durum(self,deger):
        if deger not in self.gecerli_durumlar:
            raise ValueError(f"geçersiz durum:{deger}")
        self._durum=deger
    def urun_ek(self,urun_adi):
        if self.durum !="empty":
            raise ValueError("sadece boş parsele ürün ekilebilir.")
        if not isinstance(urun_adi,str) or not urun_adi.strip():
            raise ValueError("ürün adı boş olamaz.")
        self._urun_adi=urun_adi.strip()
        self.durum="ekili"
    @abstractmethod
    def ozetle(self):
        pass
    @abstractmethod
    def beklenen_verimi_hesapla(self):
        pass

        
