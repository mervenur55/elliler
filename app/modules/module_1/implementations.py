from .base import TemelParsel
def pozitif_sayi_dogrula(deger,mesaj,tam_sayi=False):
    gecerli_tipler = int if tam_sayi else (int, float)
    if isinstance(deger, bool) or not isinstance(deger, gecerli_tipler) or not 0 < deger < float("inf"):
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
        self._dekar_basina_verim_kg = pozitif_sayi_dogrula(deger, "Dekar başına verim pozitif ve sonlu bir sayı olmalı.")
        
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
    
class ParselServisi:
    SONRAKI_DURUMLAR={ "ekili": "buyuyor" , 
                      "buyuyor": "hasada_hazir",
    }
    def __init__(self,depo):
        self._depo=depo
    def parsel_ekle(self,parsel):
        self._depo.ekle(parsel)
    def parsel_getir(self,parsel_no):
        return self._depo.numaraya_gore_bul(parsel_no)
    def urun_ek(self,parsel_no,urun_adi):
        parsel=self.parsel_getir(parsel_no)
        parsel.urun_ek(urun_adi)
    def durum_guncelle(self,parsel_no,yeni_durum):
        parsel=self.parsel_getir(parsel_no)
        if self.SONRAKI_DURUMLAR.get(parsel.durum) != yeni_durum:
            raise ValueError("Geçersiz durum geçişi.")
        parsel.durum=yeni_durum
    def parseli_bosalt(self,parsel_no):
        parsel=self.parsel_getir(parsel_no)
        if parsel.durum != "hasada_hazir":
            raise ValueError("Yalnızca hasada hazır parsel boşaltılabilir.")
        parsel.urun_adi=None
        parsel.durum="empty"
    def urune_gore_listele(self,urun_adi):
        return [
            parsel
            for parsel in self._depo.tumunu_getir()
            if parsel.urun_adi == urun_adi
        ]
    def toplam_ekili_alan(self):
        return sum(
            parsel.alan_dekar
            for parsel in self._depo.tumunu_getir()
            if parsel.durum != "empty"
        )
    def hasada_hazir_parselleri_listele(self):
        return self._depo.duruma_gore_filtrele("hasada_hazir")
    def hasadi_tamamla(self, parsel_no, hasat_kaydet):
        parsel = self.parsel_getir(parsel_no)
        if parsel.durum != "hasada_hazir":
            raise ValueError("Yalnızca hasada hazır parselin hasadı kaydedilebilir.")

        hasat_kaydi = hasat_kaydet(parsel.parsel_no, parsel.urun_adi)
        self.parseli_bosalt(parsel_no)
        return hasat_kaydi

        

    
    