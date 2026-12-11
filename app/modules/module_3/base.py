# app/modules/module_3/base.py
from abc import ABC, abstractmethod
from datetime import date

class HasatTemel(ABC):
    GECERLİ_KALİTELER=('A','B','C')
    GECERLİ_DURUMLAR=('recorded','stored','spoiled','sold')
    def __init__(self,hasat_id,parsel_id,urun_adi,miktar_kg,kalite,durum='recorded'):
        self.hasat_id=hasat_id
        self.parsel_id=parsel_id
        self.urun_adi=urun_adi
        self.kalite=kalite
        self.durum=durum
        self.miktar_kg=miktar_kg
        self.hasat_tarihi=date.today()

    #hasat miktarını döndürür
    @property
    def miktar_kg(self):
        return self.__miktar_kg

    #ürün adı döndürür
    @property
    def urun_adi(self):
        return self.__urun_adi
    #ürün adının boş olmasını engeller
    @urun_adi.setter
    def urun_adi(self,deger):
        if not isinstance(deger,str):
            raise TypeError('ürün adi metin olmalıdır.')
        if not deger.strip():
            raise ValueError('ürün adı boş olamaz.')
        self.__urun_adi=deger.strip()

    #hasat numarasını döndürür.
    @property
    def hasat_id(self):
        return self.__hasat_id

    #hasat numarısnın geçerliliğini kontrol eder

    @hasat_id.setter
    def hasat_id(self,deger):
        if type(deger) != int:
            raise TypeError('hast ID tam sayı olmalıdır.')
        if deger <=0:
            raise ValueError('hasat ID pozitif olmalıdır.')
        self.__hasat_id=deger

    #parsel kimliğini döndürür.
    @property
    def parsel_id(self):
        return self.__parsel_id

    #parsel kimliliğinin geçerliliğini kontrol eder.
    @parsel_id.setter
    def parsel_id(self,deger):
        if type(deger) != int:
            raise TypeError('parsel ID tam sayı olmalı')
        if deger <=0:
            raise ValueError('parsel ID pozitif olmalı')
        self.__parsel_id=deger
    #kalite seviyesini döndürür.
    @property
    def kalite(self):
        return self.__kalite
    #ürün kalitesi seviyesi
    @kalite.setter
    def kalite(self,deger):
        if not isinstance(deger,str):
            raise TypeError('kalite metin olmalıdır.')

        deger=deger.strip().upper()
        if deger not in self.GECERLİ_KALİTELER:
            raise ValueError('Kalite A, B veya C olmalıdır')
        self.__kalite =deger
    #hasat durumu
    @property
    def durum(self):
        return self.__durum
    #hasat durumunun geçerliliğini kontrol eder.
    @durum.setter
    def durum(self,deger):
        if deger not in self.GECERLİ_DURUMLAR:
            raise ValueError('geçersiz hasat durumu')
        self.__durum=deger

    #alt sınıfların depolama koşullarını tanımlamasını sağlar.
    @abstractmethod
    def depolama_kosullari(self):
        pass

    #alt sınıfların kalite değerlendirmesi yapmasını sağlar.
    @abstractmethod
    def kalite_degerlendir(self):
        pass

    #hasat miktarının geçerliliğini kontrol eder.
    @miktar_kg.setter
    def miktar_kg(self,deger):
        if type(deger) not in (int, float):
            raise TypeError('hasast miktarı tam sayı olmalıdır')
        if deger<=0:
            raise ValueError('hasat miktarı tam sayı olmalıdır')

        self.__miktar_kg =deger

    #geçerli kalite seviylerini listeler
    @classmethod
    def kalite_seviyeleri(cls):
        return cls.GECERLİ_KALİTELER
    #geçerli hasat durumlarını listeler
    @classmethod
    def hasat_durumlari(cls):
        return cls.GECERLİ_DURUMLAR

    #kilogramı tona dönüştürür
    @staticmethod
    def tona_donustur(miktar):
        if miktar <0:
            raise ValueError('miktar negatif olamaz.')
        return miktar/1000
    #dekar basına hasat verimini hesaplar
    @staticmethod
    def verim_hesapla(miktar,alan):
        if alan <=0:
            raise ValueError('alan pozitif olmalıdır')
        if miktar <0:
            raise ValueError('miktar negatif olamaz')
        return miktar/alan

    #hasat tarihini döndürür.
    @property
    def hasat_tarihi(self):
        return self.__hasat_tarihi

    #hasat tarihinin geçerliliğini kontrol eder.
    @hasat_tarihi.setter
    def hasat_tarihi(self,deger):
        if type(deger) is not date:
            raise TypeError('Hasat tarihi date türünde olmalıdır.')
        if deger > date.today():
            raise ValueError('Hasat tarihi gelcekte olamaz.')
        self.__hasat_tarihi =deger


    #hasattan itibaren geçen gün sayısını hesaplar.
    def hasattan_gecen_gun(self):
        fark= date.today() - self.hasat_tarihi
        return fark.days

    #hasadın hangi ayda yapılduğını döndürür.
    def hasat_ayi(self):
        return self.hasat_tarihi.month

    #hasadın hangi yılda yapıldığını döndürür.
    def hasat_yili(self):
        return self.hasat_tarihi.year
    

        
        
