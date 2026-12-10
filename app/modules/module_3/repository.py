from app.modules.module_3.base import HasatTemel
from datetime import date

#hasat kayıtlarının yönetilmesini sağlar.
class HasatRepository:

    def __init__(self):
        self.__kayitlar = {}


    #hasat ID'sinin geçerliliğini kontrol eder.
    @staticmethod
    def id_kontrolu(hasat_id):
        if type(hasat_id) is not int:
            raise ValueError('hasat ID tam sayı olmalıdır.')

        if hasat_id <=0:
            raise ValueError('hasat ID pozitif olmalıdır.')

    #yeni hasat kaydı ekler.
    def ekle(self,hasat):
        if not isinstance(hasat,HasatTemel):
            raise TypeError('geçerli bir hasat nesnesi girilmelidir.')

        hasat_id=hasat.hasat_id
        self.id_kontrolu(hasat_id)

        if hasat_id in self.__kayitlar:
            raise ValueError('bu ID ile kayıt zaten bulunmaktadır.')

        self.__kayitlar[hasat_id]=hasat
        return hasat
    
    
    #ID numarasından hasat kaydını bulma
    def id_ile_bul(self,hasat_id):
        self.id_kontrolu(hasat_id)

        if hasat_id not in self.__kayitlar:
            raise KeyError('hasat kaydı bulunamadı.')

        return self.__kayitlar[hasat_id]
    
    #istenilen hasat kaydını siler.
    def sil(self,hasat_id):
        hasat= self.id_ile_bul(hasat_id)
        del self.__kayitlar[hasat_id]
        return hasat

    #bütün hasat kayıtlarını liste olarak döndürür.
    def tum_kayitlar(self):
        return list(self.__kayitlar.values())

    #toplam hasat kaydı sayısını döndürür.
    def kayit_sayisi(self):
        return len(self.__kayitlar)

    #belirtilen ID ile kayıt olup olmadığını kontrol eder.
    def kayit_var_mi(self,hasat_id):
        self.id_kontrolu(hasat_id)
        return hasat_id in self.__kayitlar

    #repository içerisinde kayıt bulunup bulunmadığını kontrol eder.
    def bos_mu(self):
        return self.kayit_sayisi() ==0

    #belirtilen parsele ait hasat kayıtlarını listeler
    def parsele_gore_filtrele(self,parsel_id):
        if type(parsel_id) is not int:
            raise ValueError('Parsel ID tam sayı olmalıdır.')
        if parsel_id <=0:
            raise ValueError('Parsel ID pozitif olmalıdır.')

        sonuc=[]
        for hasat in self.__kayitlar.values():
            if hasat.parsel_id == parsel_id:
                sonuc.append(hasat)
        return sonuc
    #ürün adına göre hasat kayıtlarını filtreler
    def urune_gore_filtrele(self,urun_adi):
        if not isinstance(urun_adi,str):
            raise TypeError('ürün adı metin olamlıdır.')
        urun_adi=urun_adi.strip().casefold()
        if not urun_adi:
            raise ValueError('ürün adı boş olamaz')

        sonuc=[]
        for hasat in self.__kayitlar.values():
            if hasat.urun_adi.casefold() == urun_adi:
                sonuc.append(hasat)
        return sonuc

    #hasat durumuna göre kayıtları filtreler.
    def duruma_gore_filtrele(self,durum):
        if not isinstance(durum,str):
            raise TypeError('durum metin olmalıdır')
        durum=durum.strip().lower()
        if durum not in HasatTemel.hasat_durumlari():
            raise ValueError('geçersiz hasat durumu')

        sonuc=[]
        for hasat in self.__kayitlar.values():
            if hasat.durum==durum:
                sonuc.append(hasat)
        return sonuc

    #hasat kalitesine göre kayıtları filtreler.
    def kaliteye_gore_filtrele(self,kalite):
        if not isinstance(kalite,str):
            raise TypeError('kalite metin olmalıdır.')
        kalite =kalite.strip().upper()
        if kalite not in HasatTemel.kalite_seviyeleri():
            raise ValueError('geçersiz kalite seviyesi')

        sonuc=[]
        for hasat in self.__kayitlar.values():
            if hasat.kalite == kalite:
                sonuc.append(hasat)
        return sonuc

    #mevcud hasat kaydını günceller.
    def guncelle(self,hasat):
        if not isinstance(hasat,HasatTemel):
            raise TypeError('Geçerli bir hasat nesnesi girilmelidir.')

        hasat_id =hasat.hasat_id
        self.id_ile_bul(hasat_id)
        self.__kayitlar[hasat_id]=hasat
        return hasat

    #tarih değerinin geçerliliğini kontrol eder.
    @staticmethod
    def tarih_kontrolu(tarih):
        if type(tarih) is not date:
            raise TypeError('tarih date türünden olmalıdır.')

    #belirli bir tarihte yapılan hasatları listeler.
    def tarihe_gore_filtrele(self,tarih):
        self.tarih_kontrolu(tarih)
        sonuc=[]
        for hasat in self.__kayitlar.values():
            if hasat.hasat_tarihi == tarih:
                sonuc.append(hasat)
        return sonuc

    #ik, tarih arasındaki hasatları listeler.
    def tarih_araligina_gore_filtrele(self,baslangic,bitis):
        self.tarih_kontrolu(baslangic)
        self.tarih_kontrolu(bitis)

        if baslangic > bitis:
            raise ValueError('başlangıç tarihi bitiş tarihinden sonra olamaz')

        sonuc=[]
        for hasat in self.__kayitlar.values():
            if baslangic <=hasat.hasat_tarihi <= bitis:
                sonuc.append(hasat)
        return sonuc

    #belirli bir yıl ve aya ait hasatları listeler.
    def aya_gore_filtrele(self,yil,ay):
        if type(yil) is not int or type(ay) is not int:
            raise TypeError('yıl ve ay tam sayı olmalıdır.')
        if not 1<= ay <=12:
            raise ValueError(' ay 1 ile 12 arasında olmalıdır.')
        if not 1<= yil <=9999:
            raise ValueError('geçersiz yıl.')

        sonuc=[]
        for hasat in self.__kayitlar.values():
            if hasat.hasat_yili() == yil and hasat.hasat_ayi() == ay:
                sonuc.append(hasat)
        return sonuc

    #ürün adıının bir kısmına göre hasatı arar.
    def hasat_ara(self,kelime):
        if not isinstance(kelime,str):
            raise TypeError('Arama kelimesi metin olmalıdır.')
        kelime=kelime.strip().casefold()
        if not kelime:
            raise ValueError('arama kelimesi boş olamaz')

        sonuc=[]
        for hasat in self.__kayitlar.values():
            if kelime in hasat.urun_adi.casefold():
                sonuc.append(hasat)
        return sonuc

    #hasadın miktarını döndürür.
    @staticmethod
    def miktar_getir(hasat):
        return hasat.miktar_kg

    #hasadın tarihini döndürür
    @staticmethod
    def tarih_getir(hasat):
        return hasat.hasat_tarihi

    #hasadın ürün adını döndürür.
    @staticmethod
    def urun_adi_getir(hasat):
        return hasat.urun_adi.casefold()

    #hasatları miktarları,tarihlerine ve ürün adlarına göre sıralar.
    def miktara_gore_sirala(self,azalan=False):
        hasatlar=self.tum_kayitlar()
        return sorted(hasatlar,key=self.miktar_getir,reverse=azalan)

    def tarihe_gore_sirala(self,azalan=False):
        hasatlar =self.tum_kayitlar()
        return sorted(hasatlar,key=self.tarih_getir,reverse=azalan)
    
    def urun_adina_gore_sirala(self):
        hasatlar=self.tum_kayitlar()
        return sorted(hasatlar,key=self.urun_adi_getir)

    

    
    
        

     







       
