from abc import ABC, abstractmethod
# Bütün parsel türlerinin ortak bilgilerini ve kurallarını tutar.
class TemelParsel(ABC):
    gecerli_durumlar=("empty","ekili","buyuyor","hasada_hazir")
    durum_etiketleri={
        "empty":"Boş",
        "ekili":"Ekili",
        "buyuyor":"Büyüyor",
        "hasada_hazir":"Hasada hazır",
    }
# Parselin ilk bilgilerini kaydeder ve parseli boş başlatır.
    def __init__(self,parsel_no,ad,alan_dekar,toprak_turu):
        self._parsel_no=parsel_no
        self.ad=ad
        self.alan_dekar=alan_dekar
        self._toprak_turu=toprak_turu
        self._urun_adi=None
        self._durum_gecmisi = []
        self._notlar = []
        self.durum="empty"
# Parselin numarasını verir. 
    @property
    def parsel_no(self):
        return self._parsel_no
# Parselin adını verir.
    @property
    def ad(self):
        return self._ad
# Parsel adını kontrol edip başındaki ve sonundaki boşlukları siler.
    @ad.setter
    def ad(self,deger):
        if not isinstance(deger,str) or not deger.strip():
            raise ValueError("Parsel adı boş olamaz.")
        self._ad=deger.strip()
# Parselin toprak türünü verir.
    @property
    def toprak_turu(self):
        return self._toprak_turu
# Parseldeki ürünün adını verir.
    @property
    def urun_adi(self):
        return self._urun_adi
# Ürün adını kontrol eder ve None gelirse ürün bilgisini temizler.
    @urun_adi.setter
    def urun_adi(self,deger):
        if deger is not None:
            if not isinstance(deger,str) or not deger.strip():
                raise ValueError("Ürün adı boş olamaz.")
            deger=deger.strip()
        self._urun_adi=deger
# Parselin alanını dekar olarak verir.
    @property
    def alan_dekar(self):
        return self._alan_dekar
# Alan geçerliyse yeni değeri kaydeder.
    @alan_dekar.setter
    def alan_dekar(self, deger):
        if not self.alan_gecerli_mi(deger):
            raise ValueError("Parsel alanı pozitif ve sonlu bir sayı olmalı.")
        self._alan_dekar = deger
# Parselin o anki durumunu verir.
    @property
    def durum(self):  
        return self._durum
# Geçerli durumu kaydeder ve geçmiş listesine ekler.   
    @durum.setter
    def durum(self,deger):
        if deger not in self.gecerli_durumlar:
            raise ValueError(f"Geçersiz durum:{deger}")
        self._durum=deger
        self._durum_gecmisi.append(deger)
# Parselin geçtiği durumları sırayla döndürür.
    @property
    def durum_gecmisi(self):
        return list(self._durum_gecmisi)
# Boş parsele ürün ekler ve durumunu ekili yapar.
    def urun_ek(self,urun_adi):
        if self.durum !="empty":
            raise ValueError("Sadece boş parsele ürün ekilebilir.")
        if not isinstance(urun_adi,str) or not urun_adi.strip():
            raise ValueError("Ürün adı boş olamaz.")
        self.urun_adi=urun_adi.strip()
        self.durum="ekili"
# Alanın pozitif ve sonlu bir sayı olup olmadığını kontrol eder.
    @staticmethod
    def alan_gecerli_mi(deger):
        if isinstance(deger,bool) or not isinstance(deger,(int,float)):
            return False
        return 0< deger<float("inf")
# Dekar değerini metrekareye çevirir.   
    @staticmethod
    def dekari_metrekareye_cevir(alan_dekar):
        if not TemelParsel.alan_gecerli_mi(alan_dekar):
            raise ValueError("Parsel alanı pozitif olmalıdır.")
        return alan_dekar*1000
# Çağrıldığı parsel türünden boş bir parsel oluşturur.
    @classmethod
    def bos_parsel_olustur(cls,parsel_no,ad,alan_dekar, toprak_turu, **tur_bilgileri):
        return cls(parsel_no, ad, alan_dekar, toprak_turu, **tur_bilgileri)
# Sözlükteki bilgileri kullanarak bir parsel oluşturur.
    @classmethod
    def sozlukten_parsel_olustur(cls,veriler):
        try:
            return cls.bos_parsel_olustur(**veriler)
        except TypeError as hata:
            raise ValueError(f"Parsel bilgileri geçersiz: {hata}") from hata
# Parselin ortak bilgilerini sözlük olarak döndürür.
    def sozluge_cevir(self):
        return {
            "parsel_no": self.parsel_no,
            "ad": self.ad,
            "alan_dekar": self.alan_dekar,
            "toprak_turu": self.toprak_turu,
            "durum": self.durum,
            "urun_adi": self.urun_adi,
        }

# Parsel yazdırıldığında kendi özetini gösterir.
    def __str__(self):
        return self.ozetle() 
# Numaraları aynı olan iki parseli eşit sayar.
    def __eq__(self, diger):
        if not isinstance(diger, TemelParsel):
            return NotImplemented
        return self.parsel_no == diger.parsel_no

# Aynı numaralı parseller için aynı karma değerini üretir.
    def __hash__(self):
        return hash(self.parsel_no)

# Parselin sınıfını ve numarasını gösterir.
    def __repr__(self):
        return f"{type(self).__name__}({self.parsel_no!r})"

# Parsele yeni bir not ekler.
    def not_ekle(self, metin):
        if not isinstance(metin, str) or not metin.strip():
            raise ValueError("Parsel notu boş olamaz.")

        self._notlar.append(metin.strip())

# Parsele eklenen bütün notları döndürür.
    def notlari_getir(self):
        return list(self._notlar)
# Her parsel türünün kendi özetini yazmasını zorunlu kılar.   
    @abstractmethod
    def ozetle(self):
        pass
# Her parsel türünün kendi verim hesabını yazmasını zorunlu kılar. 
    @abstractmethod
    def beklenen_verimi_hesapla(self):
        pass

        
