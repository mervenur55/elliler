# app/modules/module_3/implementations.py
from app.modules.module_3.base import HasatTemel
from app.modules.module_3.repository import HasatRepository

#tahıl ürünlerini hasat bilgilerini yönetir
class TahilHasadi(HasatTemel):
    def __init__(self,hasat_id,parsel_id,urun_adi, miktar_kg,kalite ,nem_orani,durum='recorded'):
        super().__init__(hasat_id,parsel_id,urun_adi,miktar_kg,kalite,durum)
        self.nem_orani=nem_orani

    #tahılın nem oranını döndürür
    @property
    def nem_orani(self):
        return self.__nem_orani

    #nem oranın geçerliliğini kontrol eder
    @nem_orani.setter
    def nem_orani(self,deger):
        if type(deger) not in (int,float):
            raise TypeError('nem oranı sayısal olmalıdır.')
        if not 0<= deger <=100:
            raise ValueError('nem oranı 0 ile 100 arasında olmalıdır.')
        self.__nem_orani =deger

    #tahılın depolama koşullarını belirler
    def depolama_kosullari(self):
        return 'kuru, serin ve havalandırılan ortamda saklayın'

    def kalite_degerlendir(self):
        return f'tahıl kalitesi: {self.kalite}, Nem oranı : %{self.nem_orani}'

    #nem oranın verilen sınırı aşıp aşmadığını kontrol eder.
    def nem_kontrolu(self,nem_siniri):
        if type(nem_siniri) not in (int,float):
            raise TypeError('nem sınırı sayısal olmalıdır.')
        if not 0<= nem_siniri<=100:
            raise ValueError('geçersiz nem sınırı.')
        return self.nem_orani<=nem_siniri

    #tahılın içerdiği su miktarını hesaplar.
    def su_miktari(self):
        return self.miktar_kg*self.nem_orani/100

    # tahılın kuru madde miktarını hesaplar.
    def kuru_madde_miktari(self):
        return self.miktar_kg-self.su_miktari()


    #sebze ürünlerini kontrol eder
class SebzeHasadi(HasatTemel):

    def __init__(self,hasat_id,parsel_id,urun_adi, miktar_kg,kalite ,raf_omru,durum='recorded'):
        super().__init__(hasat_id,parsel_id,urun_adi,miktar_kg,kalite,durum)
        self.raf_omru=raf_omru

    #sebzenin raf ömrünü döndürür
    @property
    def raf_omru(self):
        return self.__raf_omru

    #raf ömrünün geçerliliğini kontrol edr
    @raf_omru.setter
    def raf_omru(self,deger):
        if type(deger)!=int:
            raise TypeError('raf ömrü değeri tam sayı olmalıdır.')
        if deger<=0:
            raise ValueError('raf ömrü değeri pozitif olmalıdır.')
        self.__raf_omru=deger

    #sebzenin depolama koşulları
    def depolama_kosullari(self):
        return f'ürün türüne uygun ortam, tahmini raf ömrü{self.raf_omru} gün.'

    #sebzenin kalite ve raf ömrü bilgilerini değerlendirir.
    def kalite_degerlendir(self):
        return f'sebze kalitesi:{self.kalite},Raf ömrü: {self.raf_omru} gün'

    #geçen gün sayısının geçerliliğini kontrol eder.
    def gecen_gun_konrolu(self,gecen_gun):
        if type(gecen_gun) != int:
            raise TypeError('gün sayısı tam sayı olmalıdır.')
        if gecen_gun<0:
            raise ValueError('gün sayısı negatif olmaz')

    #kalan tahmini raf ömrünü hesaplar.
    def kalan_raf_omru(self,gecen_gun):
        self.gecen_gun_konrolu(gecen_gun)
        return max(0, self.raf_omru - gecen_gun)

    #tahmini raf ömrünün bittip bitmediğini kontol eder.
    def raf_omru_doldu_mu(self,gecen_gun):
        return self.kalan_raf_omru(gecen_gun)==0

    #meyve ürünlerinin hasat bilgilerini yönetir.
class MeyveHasadi(HasatTemel):
    def __init__(self,hasat_id,parsel_id,urun_adi,miktar_kg,kalite,kalibre,durum='recorded'):
        super().__init__(hasat_id,parsel_id,urun_adi,miktar_kg,kalite,durum)
        self.kalibre=kalibre

    #meyvenin milimetre cinsinden çapını döndürür
    #birimleri kendim belirledim
    @property
    def kalibre(self):
        return self.__kalibre

    #kalibre değerinin geçerliliğini kontrol eder.
    @kalibre.setter
    def kalibre(self,deger):
        if type(deger) not in (int,float):
            raise TypeError('kalibre değeri sayısal olmalıdır.')
        if deger <=0:
            raise ValueError('kalibre değeri pozitif olmalıdır.')
        self.__kalibre = deger

    #meyvenin depolama koşullarını belirler.
    def depolama_kosullari(self):
        return 'meyve türüne uygun sıcaklık ve nemde, ezilmeden saklanmalıdır.'

    #meyvenin kalite ve kalibre bilgilerini degerlendirir.
    def kalite_degerlendir(self):
        return f'meyve kalitesi: {self.kalite}, kalibre: {self.kalibre} mm'

    #meyve çapını santimetreye dönüştürür.
    def santimetreye_donustur(self):
        return self.kalibre / 10

    #meyvenin istenen boyut aralığında olup olmadığını kontrol eder
    def kalibre_kontrolu(self,alt_sinir,ust_sinir):
        if type(alt_sinir) not in (int,float):
            raise TypeError ('alt sınır sayısal olmalıdır.')
        if type(ust_sinir) not in (int,float):
            raise ValueError('üst sınır sayısal olmalıdır.')
        if not 0 < alt_sinir <= ust_sinir:
            raise ValueError('geçersiz kalibre aralığı.')
        return alt_sinir <= self.kalibre <= ust_sinir

#hasat işlemlerini ve iş kurallarını yönetir.
class HasatServisi:
    #servis için repository(hasat veri deposu) nesnesini tanımlar.
    def __init__(self,repository):
        if not isinstance(repository,HasatRepository):
            raise TypeError('geçerli bir hasat veri deposu girilmelidir.')

        self.__repository=repository

    #kullanılan veri deposunu döndürür
    @property
    def repository(self):
        return self.__repository

    #yeni bir tahıl hasadı oluşturur.
    def tahil_olustur(self,hasat_id,parsel_id,urun_adi,miktar_kg,kalite,nem_orani):
        hasat = TahilHasadi(hasat_id, parsel_id, urun_adi, miktar_kg, kalite, nem_orani)
        self.__repository.ekle(hasat)
        return hasat


    #yeni bir sebze hasadı oluşturur.
    def sebze_olustur(self,hasat_id,parsel_id,urun_adi,miktar_kg,kalite,raf_omru):
        hasat = SebzeHasadi(hasat_id,parsel_id,urun_adi,miktar_kg,kalite,raf_omru)
        self.__repository.ekle(hasat)
        return hasat

    #yeni bir meyve hasadı oluşturur
    def meyve_olustur(self,hasat_id,parsel_id,urun_adi,miktar_kg,kalite,kalibre):
        hasat=MeyveHasadi(hasat_id,parsel_id,urun_adi,miktar_kg,kalite,kalibre)
        self.__repository.ekle(hasat)
        return hasat

    #hasat numarasına göre kayıt bilgilerini getirir
    def hasat_getir(self,hasat_id):
        return self.__repository.id_ile_bul(hasat_id)

    #belirtilen parsele ait hasat kayıtlarını getirir.
    def parsel_hasatlari(self,parsel_id):
        return self.__repository.parsele_gore_filtrele(parsel_id)

    #belirtilen parsele ait toplam hast miktarını hesaplar
    def parsel_toplam_hasat(self,parsel_id):
        kayitlar = self.parsel_hasatlari(parsel_id)
        toplam=0
        for hasat in kayitlar:
            toplam+= hasat.miktar_kg
        return toplam
    
    #hasatın güncel dururmunu getirir.
    def hasat_durumu(self,hasat_id):
        hasat=self.hasat_getir(hasat_id)
        return hasat.durum

    #hasadın depoya uygun olup olmadığını kontrol eder.
    def depolanabilir_mi(self,hasat_id):
        hasat =self.hasat_getir(hasat_id)
        return hasat.durum == 'recorded'

    #hasadı depoya alır.
    def depoya_al(self,hasat_id):
        hasat= self.hasat_getir(hasat_id)

        if not self.depolanabilir_mi(hasat_id):
            raise ValueError('sadece kaydedilmiş hasatlar depolanabilir.')

        hasat.durum='stored'
        self.__repository.guncelle(hasat)
        return hasat
    #hasadın bozulmuş olup olmadığını kontrol eder.
    def bozulabilir_mi(self,hasat_id):
        hasat=self.hasat_getir(hasat_id)
        return hasat.durum in ('recorded','stored')

    #hasadı bozulmuş olarak işaretler
    def bozulmus_isaretle(self,hasat_id):
        hasat=self.hasat_getir(hasat_id)
    
        if not self.bozulabilir_mi(hasat_id):
            raise ValueError('bu hasat bozulmuş olarak işaretlenmez.')
        hasat.durum='spoiled'
        self.__repository.guncelle(hasat)
        return hasat

    #depolanmış hasadın satışa uygun olup olmadığını kontrol eder.
    def satilabilir_mi(self,hasat_id):
        hasat= self.hasat_getir(hasat_id)
        return hasat.durum =='stored'

    #hasadı satılmış olarak işaretler.
    def satis_yap(self,hasat_id):
        hasat= self.hasat_getir(hasat_id)

        if not self.satilabilir_mi(hasat_id):
            raise ValueError('sadece depolanmış hasatlar satılabilir.')


        hasat.durum='sold'
        self.__repository.guncelle(hasat)
        return hasat


    #depoda bulunan hasatları listeler
    def depodaki_hasatlar(self):
        return self.__repository.duruma_gore_filtrele('stored')

    #bozulmuş hasatları listeler
    def bozulmus_hasatlar(self):
        return self.__repository.duruma_gore_filtrele('spoiled')

    #satılmış hasatları listeler
    def satilmis_hasatlar(self):
        return self.__repository.duruma_gore_filtrele('sold')

        
    


    

    

    

    

        

