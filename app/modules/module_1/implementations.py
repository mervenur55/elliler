from .base import TemelParsel
class TahilParseli(TemelParsel):
    def __init__(self,parsel_no,ad,alan_dekar,toprak_turu,tahil_turu,dekar_basina_verim_kg):
        super().__init__(parsel_no,ad,alan_dekar,toprak_turu)
        self._tahil_turu=tahil_turu
        self.dekar_basina_verim_kg=dekar_basina_verim_kg
    @property
    def tahil_turu(self):
        return self._tahil_turu
    @property
    def dekar_basina_verim_kg(self):
        return self._dekar_basina_verim_kg
    @dekar_basina_verim_kg.setter
    def dekar_basina_verim_kg(self,deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            raise ValueError("dekar başına verim bir sayı olmalıdır.")
        if not 0<deger<float("inf"):
            raise ValueError("dekar başına pozitif ve sonlu sayı olmalıdır.")
        self._dekar_basina_verim_kg=deger
    def ozetle(self):
        etiket=self.durum_etiketleri[self.durum]
        return f"{self.parsel_no} | {self.ad} | {self.alan_dekar} dekar | {etiket}"
    def beklenen_verimi_hesapla(self):
        return self.alan_dekar*self.dekar_basina_verim_kg  