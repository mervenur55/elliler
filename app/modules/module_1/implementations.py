from .base import TemelParsel
# Sayının pozitif ve sonlu olup olmadığına bakar, değilse hata verir.
def pozitif_sayi_dogrula(deger,mesaj,tam_sayi=False):
    gecerli_tipler = int if tam_sayi else (int, float)
    if isinstance(deger, bool) or not isinstance(deger, gecerli_tipler) or not 0 < deger < float("inf"):
        raise ValueError(mesaj)
    return deger
    
# Tahıl ekilen parseli temsil eder.
class TahilParseli(TemelParsel):
# Parsel bilgilerini üst sınıfa yollar, tahıl bilgisini kaydeder.
    def __init__(self,parsel_no,ad,alan_dekar,toprak_turu,tahil_turu,dekar_basina_verim_kg):
        super().__init__(parsel_no,ad,alan_dekar,toprak_turu)
        self._tahil_turu=tahil_turu
        self.dekar_basina_verim_kg=dekar_basina_verim_kg
# Tahıl türünü döndürür.
    @property
    def tahil_turu(self):
        return self._tahil_turu
# Dekar başına verimi (kg) döndürür.
    @property
    def dekar_basina_verim_kg(self):
        return self._dekar_basina_verim_kg
# Verim sıfırdan büyük bir sayı değilse hata verir.
    @dekar_basina_verim_kg.setter
    def dekar_basina_verim_kg(self,deger):
        self._dekar_basina_verim_kg = pozitif_sayi_dogrula(deger, "Dekar başına verim pozitif ve sonlu bir sayı olmalı.")
# Parselin numarasını, adını, alanını ve durumunu tek satırda gösterir.      
    def ozetle(self):
        etiket=self.durum_etiketleri[self.durum]
        return f"{self.parsel_no} | {self.ad} | {self.alan_dekar} dekar | {etiket}"
# Alanı dekar başına verimle çarpıp beklenen verimi bulur.  
    def beklenen_verimi_hesapla(self):
        return self.alan_dekar*self.dekar_basina_verim_kg
#Tahıl parselini bilgilerini sözlüğe çevirir.
    def sozluge_cevir(self):
        sozluk=super().sozluge_cevir()
        sozluk["tur"]="TahilParseli"
        sozluk["tahil_turu"]=self.tahil_turu
        sozluk["dekar_basina_verim_kg"]=self.dekar_basina_verim_kg
        return sozluk
# Sebze ekilen parseli temsil eder.     
class SebzeParseli(TemelParsel):
# Parsel bilgilerini üst sınıfa yollar, sulama ve verim bilgisini kaydeder.
    def __init__(self,parsel_no, ad, alan_dekar, toprak_turu, sulama_araligi_gun, dekar_basina_verim_kg):
        super().__init__(parsel_no,ad,alan_dekar,toprak_turu)
        self.sulama_araligi_gun=sulama_araligi_gun
        self.dekar_basina_verim_kg=dekar_basina_verim_kg
# Kaç günde bir sulanacağını döndürür.
    @property
    def sulama_araligi_gun(self):
        return self._sulama_araligi_gun
# Sulama aralığı pozitif tam sayı değilse hata verir.   
    @sulama_araligi_gun.setter
    def sulama_araligi_gun(self,deger):
        self._sulama_araligi_gun=pozitif_sayi_dogrula(deger,"Sulama aralığı pozitif bir tam sayı olmalıdır.", tam_sayi=True)
# Dekar başına verimi (kg) döndürür.
    @property
    def dekar_basina_verim_kg(self):
        return self._dekar_basina_verim_kg
# Verim sıfırdan büyük bir sayı değilse hata verir.   
    @dekar_basina_verim_kg.setter
    def dekar_basina_verim_kg(self,deger):
        self._dekar_basina_verim_kg = pozitif_sayi_dogrula(deger, "Dekar başına verim pozitif ve sonlu bir sayı olmalıdır.")
# Parsel özetinin sonuna sulama aralığını ekler.
    def ozetle(self):
        etiket = self.durum_etiketleri[self.durum]
        return f"{self.parsel_no} | {self.ad} | {self.alan_dekar} dekar | {etiket} | {self.sulama_araligi_gun} günde bir sulanır"
# Alanı dekar başına verimle çarpıp beklenen verimi bulur.    
    def beklenen_verimi_hesapla(self):
        return self.alan_dekar*self.dekar_basina_verim_kg
#Sebze parselinin bilgilerini sözlüğe çevirir.
    def sozluge_cevir(self):
        sozluk=super().sozluge_cevir()
        sozluk["tur"]="SebzeParseli"
        sozluk["sulama_araligi_gun"]=self.sulama_araligi_gun
        sozluk["dekar_basina_verim_kg"]=self.dekar_basina_verim_kg
        return sozluk

# Meyve bahçesi olan parseli temsil eder.
class MeyveBahcesi(TemelParsel):
# Parsel bilgilerini üst sınıfa yollar, ağaç bilgisini kaydeder.
    def __init__(self, parsel_no, ad, alan_dekar, toprak_turu, agac_sayisi, agac_basina_verim_kg):
        super().__init__(parsel_no,ad,alan_dekar,toprak_turu)
        self.agac_sayisi=agac_sayisi
        self.agac_basina_verim_kg=agac_basina_verim_kg
# Ağaç sayısını döndürür.
    @property
    def agac_sayisi(self):
        return self._agac_sayisi
# Ağaç sayısı pozitif tam sayı değilse hata verir.
    @agac_sayisi.setter
    def agac_sayisi(self,deger):
        self._agac_sayisi = pozitif_sayi_dogrula(deger, "Ağaç sayısı pozitif bir tam sayı olmalıdır.", tam_sayi=True)
# Ağaç başına verimi (kg) döndürür.
    @property
    def agac_basina_verim_kg(self):
        return self._agac_basina_verim_kg
# Ağaç başına verim sıfırdan büyük bir sayı değilse hata verir.
    @agac_basina_verim_kg.setter
    def agac_basina_verim_kg(self,deger):
        self._agac_basina_verim_kg = pozitif_sayi_dogrula(deger, "Ağaç başına verim pozitif ve sonlu bir sayı olmalıdır.")
# Parsel özetinin sonuna ağaç sayısını ekler.

    def ozetle(self):
        etiket = self.durum_etiketleri[self.durum]
        return f"{self.parsel_no} | {self.ad} | {self.alan_dekar} dekar | {etiket} | {self.agac_sayisi} ağaç"
# Ağaç sayısını ağaç başına verimle çarpıp beklenen verimi bulur.
    def beklenen_verimi_hesapla(self):
        return self.agac_sayisi*self.agac_basina_verim_kg
#Meyve bahçesinin bilgilerinin sözlüğe çevirir.
    def sozluge_cevir(self):
       sozluk=super().sozluge_cevir()
       sozluk["tur"]="MeyveBahcesi"
       sozluk["agac_sayisi"]=self.agac_sayisi
       sozluk["agac_basina_verim_kg"]=self.agac_basina_verim_kg
       return sozluk
# Sera olan parseli temsil eder.
class SeraParseli(TemelParsel):
# Parsel bilgilerini üst sınıfa yollar, sıcaklık ve verim bilgisini kaydeder.
    def __init__(
        self, parsel_no, ad, alan_dekar, toprak_turu,
        sera_sicakligi, dekar_basina_verim_kg,
    ):
        super().__init__(parsel_no, ad, alan_dekar, toprak_turu)
        self.sera_sicakligi = sera_sicakligi
        self.dekar_basina_verim_kg = dekar_basina_verim_kg
# Sera sıcaklığını (°C) döndürür.
    @property
    def sera_sicakligi(self):
        return self._sera_sicakligi
# Sıcaklık sayı değilse ya da -10 ile 60 arasında değilse hata verir.
    @sera_sicakligi.setter
    def sera_sicakligi(self, deger):
        if isinstance(deger, bool) or not isinstance(deger, (int, float)):
            raise ValueError("Sera sıcaklığı bir sayı olmalıdır.")
        if not -10 <= deger <= 60:
            raise ValueError("Sera sıcaklığı -10 ile 60 °C arasında olmalıdır.")
        self._sera_sicakligi = deger
# Dekar başına verimi (kg) döndürür.
    @property
    def dekar_basina_verim_kg(self):
        return self._dekar_basina_verim_kg
# Verim sıfırdan büyük bir sayı değilse hata verir.
    @dekar_basina_verim_kg.setter
    def dekar_basina_verim_kg(self, deger):
        self._dekar_basina_verim_kg = pozitif_sayi_dogrula(
            deger, "Dekar başına verim pozitif ve sonlu bir sayı olmalı."
        )
# Parsel özetinin sonuna sera sıcaklığını ekler.
    def ozetle(self):
        etiket = self.durum_etiketleri[self.durum]
        return (
            f"{self.parsel_no} | {self.ad} | {self.alan_dekar} dekar | "
            f"{etiket} | Sera sıcaklığı: {self.sera_sicakligi} °C"
        )
# Alanı dekar başına verimle çarpıp beklenen verimi bulur.
    def beklenen_verimi_hesapla(self):
        return self.alan_dekar * self.dekar_basina_verim_kg
#Sera parselinin bilgilerini sözlüğe çevirir.
    def sozluge_cevir(self):
        sozluk=super().sozluge_cevir()
        sozluk["tur"]="SeraParseli"
        sozluk["sera_sicakligi"]=self.sera_sicakligi
        sozluk["dekar_basina_verim_kg"]=self.dekar_basina_verim_kg
        return sozluk
# Parsellerle ilgili işlemleri depo üzerinden yürütür.    
class ParselServisi:
    SONRAKI_DURUMLAR={ "ekili": "buyuyor" , 
                      "buyuyor": "hasada_hazir",
    }
# Kullanılacak depoyu dışarıdan alır. 
    def __init__(self,depo):
        self._depo=depo
# Yeni parseli depoya ekler.
    def parsel_ekle(self,parsel):
        self._depo.ekle(parsel)
# Parseli numarasından bulup getirir.
    def parsel_getir(self,parsel_no):
        return self._depo.numaraya_gore_bul(parsel_no)
# Verilen parsele ürün ekmesini parselden ister.
    def urun_ek(self,parsel_no,urun_adi):
        parsel=self.parsel_getir(parsel_no)
        parsel.urun_ek(urun_adi)
# Durumu sadece sıradaki aşamaya geçirir, başka geçişe izin vermez.
    def durum_guncelle(self,parsel_no,yeni_durum):
        parsel=self.parsel_getir(parsel_no)
        if self.SONRAKI_DURUMLAR.get(parsel.durum) != yeni_durum:
            raise ValueError("Geçersiz durum geçişi.")
        parsel.durum=yeni_durum
# Hasada hazır parseli boşaltır, ürün bilgisini siler.
    def parseli_bosalt(self,parsel_no):
        parsel=self.parsel_getir(parsel_no)
        if parsel.durum != "hasada_hazir":
            raise ValueError("Yalnızca hasada hazır parsel boşaltılabilir.")
        parsel.urun_adi=None
        parsel.durum="empty"
# Verilen ürünün ekili olduğu parselleri listeler.
    def urune_gore_listele(self,urun_adi):
        return [
            parsel
            for parsel in self._depo.tumunu_getir()
            if parsel.urun_adi == urun_adi
        ]
# Boş olmayan parsellerin alanlarını toplar.
    def toplam_ekili_alan(self):
        return sum(
            parsel.alan_dekar
            for parsel in self._depo.tumunu_getir()
            if parsel.durum != "empty"
        )
# Hasada hazır olan parselleri listeler.
    def hasada_hazir_parselleri_listele(self):
        return self._depo.duruma_gore_filtrele("hasada_hazir")
 # Verilen toprak türündeki parsellerin alanlarını toplar.
    def toprak_turune_gore_toplam_alan(self, toprak_turu):
        return sum(
            parsel.alan_dekar
            for parsel in self._depo.tumunu_getir()
            if parsel.toprak_turu == toprak_turu
        )
# Her durumda kaç parsel olduğunu sözlük olarak verir.
    def duruma_gore_sayilar(self):
        sayilar = {durum: 0 for durum in TemelParsel.gecerli_durumlar}
        for parsel in self._depo.tumunu_getir():
            sayilar[parsel.durum] += 1
        return sayilar
# Parselleri alanı büyükten küçüğe sıralar.
    def alana_gore_sirala(self):
        return sorted(
            self._depo.tumunu_getir(),
            key=lambda parsel: parsel.alan_dekar,
            reverse=True,
        )
    
# Hasat kaydını açtırır, sonra parseli boşaltır.

    def hasadi_tamamla(self, parsel_no, hasat_kaydet):
        parsel = self.parsel_getir(parsel_no)
        if parsel.durum != "hasada_hazir":
            raise ValueError("Yalnızca hasada hazır parselin hasadı kaydedilebilir.")
        

        hasat_kaydi = hasat_kaydet(parsel.parsel_no, parsel.urun_adi)
        self.parseli_bosalt(parsel_no)
        return hasat_kaydi
# Bütün parsellerin beklenen verimlerini toplar.
    def toplam_beklenen_verim(self):
        return sum(
            parsel.beklenen_verimi_hesapla()
            for parsel in self._depo.tumunu_getir()
        )

# Her ürünün kaç parselde ekili olduğunu sayar.
    def urun_sayilari(self):
        sayilar = {}
        for parsel in self._depo.tumunu_getir():
            if parsel.urun_adi is not None:
                sayilar[parsel.urun_adi] = sayilar.get(parsel.urun_adi, 0) + 1
        return sayilar 
#Birden fazlaki durumu sıradaki aşamaya geçirir.
        
    def toplu_durum_ilerlet(self, parsel_nolari):
        parseller = []
        for parsel_no in dict.fromkeys(parsel_nolari):
            parsel = self.parsel_getir(parsel_no)
            if parsel.durum not in self.SONRAKI_DURUMLAR:
                raise ValueError("Parselin durumu ilerletilemez.")
            parseller.append(parsel)
        for parsel in parseller:
            yeni_durum = self.SONRAKI_DURUMLAR[parsel.durum]
            self.durum_guncelle(parsel.parsel_no, yeni_durum)
        return parseller
#Parselleri toprak türüne göre gruplandırır.
    
    def toprak_turune_gore_grupla(self):
        gruplar = {}

        for parsel in self._depo.tumunu_getir():
            toprak = parsel.toprak_turu

            if toprak not in gruplar:
                gruplar[toprak] = []

            gruplar[toprak].append(parsel)

        return gruplar
# Beklenen verimi en yüksek olan parseli bulur.
    def en_verimli_parsel(self):
        parseller = self._depo.tumunu_getir()

        if not parseller:
            raise ValueError("Depoda kayıtlı parsel bulunmuyor.")

        en_verimli = parseller[0]

        for parsel in parseller:
            if parsel.beklenen_verimi_hesapla() > en_verimli.beklenen_verimi_hesapla():
                en_verimli = parsel

        return en_verimli
    # İki parselin beklenen verimlerini karşılaştırır.
    def verim_karsilastir(self, birinci_no, ikinci_no):
        birinci = self.parsel_getir(birinci_no)
        ikinci = self.parsel_getir(ikinci_no)

        birinci_verim = birinci.beklenen_verimi_hesapla()
        ikinci_verim = ikinci.beklenen_verimi_hesapla()

        if birinci_verim > ikinci_verim:
            sonuc = birinci.ad
        elif ikinci_verim > birinci_verim:
            sonuc = ikinci.ad
        else:
            sonuc = "Eşit"

        return {
            "birinci_verim": birinci_verim,
            "ikinci_verim": ikinci_verim,
            "verim_farki": abs(birinci_verim - ikinci_verim),
            "sonuc": sonuc
        }
    # Parsellerin kullanım oranını yüzde olarak hesaplar.
    def kullanim_orani(self):
        toplam_alan = 0
        ekili_alan = 0

        for parsel in self._depo.tumunu_getir():
            toplam_alan += parsel.alan_dekar

            if parsel.durum != "empty":
                ekili_alan += parsel.alan_dekar

        if toplam_alan == 0:
            return 0

        return round(ekili_alan / toplam_alan * 100, 2)
    # Toprak türlerine göre toplam beklenen verimi hesaplar.
    def toprak_turune_gore_verim(self):
        verimler = {}

        for parsel in self._depo.tumunu_getir():
            toprak = parsel.toprak_turu
            verim = parsel.beklenen_verimi_hesapla()

            if toprak not in verimler:
                verimler[toprak] = 0

            verimler[toprak] += verim

        return verimler
        # Parsellerin genel istatistik raporunu oluşturur.
    def istatistik_raporu(self):
        parseller = self._depo.tumunu_getir()

        toplam_alan = sum(
            parsel.alan_dekar for parsel in parseller
        )

        bos_parsel_sayisi = 0

        for parsel in parseller:
            if parsel.durum == "empty":
                bos_parsel_sayisi += 1

        return {
            "toplam_parsel": len(parseller),
            "bos_parsel": bos_parsel_sayisi,
            "ekili_parsel": len(parseller) - bos_parsel_sayisi,
            "toplam_alan": toplam_alan,
            "ekili_alan": self.toplam_ekili_alan(),
            "toplam_verim": self.toplam_beklenen_verim(),
            "kullanim_orani": self.kullanim_orani(),
            "durum_sayilari": self.duruma_gore_sayilar(),
            "toprak_verimleri": self.toprak_turune_gore_verim()
        }

    
    