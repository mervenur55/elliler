from .base import TemelParsel
def pozitif_sayi_dogrula(deger,mesaj,tam_sayi=False):
    gecerli_tipler=int if tam_sayi else (int,float)
    if isinstance(deger,bool) or not isinstance(deger,gecerli_tipler) :
        raise ValueError(mesaj)
    if not 0 <deger<float("inf"):
        raise ValueError(mesaj)
    return deger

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
      
class SebzeParseli(TemelParsel):
    def __init__(self,parsel_no, ad, alan_dekar, toprak_turu, sulama_araligi_gun, dekar_basina_verim_kg):
        super().__init__(parsel_no,ad,alan_dekar,toprak_turu)
        self.sulama_araligi_gun=sulama_araligi_gun
        self.dekar_basina_verim_kg=dekar_basina_verim_kg
    @property
    def sulama_araligi_gun(self):
        return self._sulama_araligi_gun
    @sulama_araligi_gun.setter
    def sulama_araligi_gun(self,deger):
        self._sulama_araligi_gun=pozitif_sayi_dogrula(deger,"Sulama aralığı pozitif bir tam sayı olmalıdır.", tam_sayi=True)
    @property
    def dekar_basina_verim_kg(self):
        return self._dekar_basina_verim_kg
    @dekar_basina_verim_kg.setter
    def dekar_basina_verim_kg(self,deger):
        self._dekar_basina_verim_kg = pozitif_sayi_dogrula(deger, "Dekar başına verim pozitif ve sonlu bir sayı olmalıdır.")
    def ozetle(self):
        etiket = self.durum_etiketleri[self.durum]
        return f"{self.parsel_no} | {self.ad} | {self.alan_dekar} dekar | {etiket} | {self.sulama_araligi_gun} günde bir sulanır"
    def beklenen_verimi_hesapla(self):
        return self.alan_dekar*self.dekar_basina_verim_kg
    
class MeyveBahcesi(TemelParsel):
    def __init__(self, parsel_no, ad, alan_dekar, toprak_turu, agac_sayisi, agac_basina_verim_kg):
        super().__init__(parsel_no,ad,alan_dekar,toprak_turu)
        self.agac_sayisi=agac_sayisi
        self.agac_basina_verim_kg=agac_basina_verim_kg
    @property
    def agac_sayisi(self):
        return self._agac_sayisi
    @agac_sayisi.setter
    def agac_sayisi(self,deger):
        self._agac_sayisi = pozitif_sayi_dogrula(deger, "Ağaç sayısı pozitif bir tam sayı olmalıdır.", tam_sayi=True)
    @property
    def agac_basina_verim_kg(self):
        return self._agac_basina_verim_kg
    @agac_basina_verim_kg.setter
    def agac_basina_verim_kg(self,deger):
        self._agac_basina_verim_kg = pozitif_sayi_dogrula(deger, "Ağaç başına verim pozitif ve sonlu bir sayı olmalıdır.")
    def ozetle(self):
        etiket = self.durum_etiketleri[self.durum]
        return f"{self.parsel_no} | {self.ad} | {self.alan_dekar} dekar | {etiket} | {self.agac_sayisi} ağaç"
    def beklenen_verimi_hesapla(self):
        return self.agac_sayisi*self.agac_basina_verim_kg
    

    