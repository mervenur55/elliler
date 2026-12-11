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
    def gecen_gun_kontrolu(self,gecen_gun):
        if type(gecen_gun) != int:
            raise TypeError('gün sayısı tam sayı olmalıdır.')
        if gecen_gun<0:
            raise ValueError('gün sayısı negatif olmaz')

    #kalan tahmini raf ömrünü hesaplar.
    def kalan_raf_omru(self,gecen_gun):
        self.gecen_gun_kontrolu(gecen_gun)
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

    #hasat listesindeki toplam ürün miktarını hesaplar
    @staticmethod
    def toplam_miktar_hesapla(hasatlar):
        toplam=0
        for hasat in hasatlar:
            toplam += hasat.miktar_kg
        return toplam

    #depodaki toplam ürün miktarını hesaplar.
    def toplam_stok(self):
        hasatlar= self.depodaki_hasatlar()
        return self.toplam_miktar_hesapla(hasatlar)

    #belirli bir ürünün stok miktarını hesaplar.
    def urun_stok_miktari(self,urun_adi):
        hasatlar = self.__repository.urune_gore_filtrele(urun_adi)
        toplam=0
        for hasat in hasatlar:
            if hasat.durum =='stored':
                toplam+= hasat.miktar_kg
        return toplam

    #kaliteye göre hasatları listeler
    def kaliteye_gore_hasatlar(self,kalite):
        return self.__repository.kaliteye_gore_filtrele(kalite)


    #belirli kalitedeki depolanmış ürünleri listeler
    def kaliteye_gore_stok(self,kalite):
        hasatlar= self.kaliteye_gore_hasatlar(kalite)
        sonuc =[]
        for hasat in hasatlar:
            if hasat.durum == 'stored':
                sonuc.append(hasat)
        return sonuc

    #belirli kalitedeki stok miktarını hesaplar
    def kalite_stok_miktari(self,kalite):
        hasatlar = self.kaliteye_gore_stok(kalite)
        return self.toplam_miktar_hesapla(hasatlar)

    #bozulmuş ürünlerin toplam miktarını hesaplar.
    def toplam_bozulan_miktar(self):
        hasatlar = self.bozulmus_hasatlar()
        return self.toplam_miktar_hesapla(hasatlar)

    #satılmıs ürünlerin toplam miktarını hesaplar
    def toplam_satilan_miktar(self):
        hasatlar = self.satilmis_hasatlar()
        return self.toplam_miktar_hesapla(hasatlar)

    #bütün hasatların toplam miktarını hesaplar
    def genel_hasat_miktari(self):
        hasatlar = self.__repository.tum_kayitlar()
        return self.toplam_miktar_hesapla(hasatlar)

    #toplam hasat içerisindeki bozulam yüzdesini hesaplar
    def kayip_orani(self):
        toplam = self.genel_hasat_miktari()
        if toplam ==0:
            return 0
        bozulan = self.toplam_bozulan_miktar()
        oran = (bozulan/toplam)*100
        return round(oran,2)

    #belirli bir parseldeki bozulmuş ürün miktarını hesaplar
    def parsel_bozulan_miktar(self,parsel_id):
        hasatlar =self.parsel_hasatlari(parsel_id)
        toplam=0
        for hasat in hasatlar:
            if hasat.durum=='spoiled':
                toplam+=hasat.miktar_kg
        return toplam

    #belirli bir parselin kayıp oranını hesaplar
    def parsel_kayip_orani(self,parsel_id):
        toplam=self.parsel_toplam_hasat(parsel_id)
        if toplam ==0:
            return 0
        bozulan=self.parsel_bozulan_miktar(parsel_id)
        return round((bozulan / toplam)*100,2)

    #parselin hasat verimini hesaplar.
    def parsel_verimi(self,parsel_id,alan):
        toplam =self.parsel_toplam_hasat(parsel_id)
        return HasatTemel.verim_hesapla(toplam,alan)


    #parselin hasat bilgilernin rapolarlar
    def parsel_verim_raporu(self,parsel_id,alan):
        hasatlar= self.parsel_hasatlari(parsel_id)
        toplam=self.parsel_toplam_hasat(parsel_id)
        bozulan= self.parsel_bozulan_miktar(parsel_id)
        rapor={
            'parsel_id':parsel_id,
            'alan':alan,
            'hasat_sayisi':len(hasatlar),
            'toplam_hasat_kg':toplam,
            'bozulan_miktar_kg':bozulan,
            'kayip_orani':self.parsel_kayip_orani(parsel_id),
            'verim':self.parsel_verimi(parsel_id,alan)

        }
        return rapor

    #depodaki ürünleri isimlerine göre gruplandırır.
    def urun_bazli_stok_raporu(self):
        rapor={}
        for hasat in self.depodaki_hasatlar():
            urun= hasat.urun_adi.casefold()
            if urun not in rapor:
                rapor[urun]=0
            rapor[urun]+=hasat.miktar_kg
        return rapor

    #depodaki ürünleri kalite seviyelerine göre raporlar.
    def kalite_bazli_stok_raporu(self):
        rapor={}
        for kalite in HasatTemel.kalite_seviyeleri():
            rapor[kalite] = self.kalite_stok_miktari(kalite)
        return rapor

    #sistemdeki hasat ve depo bilgilerini raporlar.
    def genel_depo_raporu(self):
        rapor={
            'toplam_kayit':self.__repository.kayit_sayisi(),
            'toplam_hasat_kg':self.genel_hasat_miktari(),
            'toplam_stok_kg':self.toplam_stok(),
            'satilan_miktar_kg':self.toplam_satilan_miktar(),
            'bozulan_miktar_kg':self.toplam_bozulan_miktar(),
            'kayip_orani':self.kayip_orani(),
            'urun_stoklari':self.urun_bazli_stok_raporu(),
            'kalite_stoklari':self.kalite_bazli_stok_raporu()
        }
        return rapor

    #depo kapasitesinin geçerliliğini kontrol eder.
    @staticmethod
    def kapasite_kontrolu(kapasite):
        if type(kapasite) not in (int,float):
            raise TypeError('kapasite sayısal olmalıdır.')
        if kapasite <=0:
            raise ValueError('kapasite pozitif olmalıdır.')

    #depoda kalan boş alanı hesaplar.
    def bos_depo_kapasitesi(self,kapasite):
        self.kapasite_kontrolu(kapasite)
        stok=self.toplam_stok()
        kalan=kapasite-stok
        return max(0,kalan)

    #deponun doluluk yüzdesini hesaplar.
    def depo_doluluk_orani(self,kapasite):
        self.kapasite_kontrolu(kapasite)
        stok=self.toplam_stok()
        oran= (stok/kapasite)*100
        return round(oran,2)

    #deponun dolu olup olmadığını kontrol eder.
    def depo_dolu_mu(self,kapasite):
        self.kapasite_kontrolu(kapasite)
        return self.toplam_stok() >= kapasite

    #hasadın depoya sığıp sığmayacağını kontrol eder.
    def depoya_sigar_mi(self,hasat_id,kapasite):
        hasat=self.hasat_getir(hasat_id)
        kalan =self.bos_depo_kapasitesi(kapasite)
        return hasat.miktar_kg <= kalan


    #kapasiteyi kontrol ederek depoya alır.
    def kapasiteli_depolama(self,hasat_id,kapasite):
        if not self.depolanabilir_mi(hasat_id):
            raise ValueError('Hasat depolanabilir durumda değil.')

        if not self.depoya_sigar_mi(hasat_id,kapasite):
            raise ValueError('depoda yeterli boş alan yok')

        return self.depoya_al(hasat_id)

    #Depo kapasitesi hakkında rapor oluşturur.
    def depo_kapasite_raporu(self,kapasite):
        self.kapasite_kontrolu(kapasite)

        rapor={
            'toplam_kapasite':kapasite,
            'mevcut_stok':self.toplam_stok(),
            'bos_kapasite':self.bos_depo_kapasitesi(kapasite),
            'doluluk_orani':self.depo_doluluk_orani(kapasite),
            'depo_dolu_mu':self.depo_dolu_mu(kapasite)
        }
        return rapor

    #belirli bir tarihteki hasat miktarını hesaplar.
    def gunluk_hasat_miktari(self,tarih):
        hasatlar =self.__repository.tarihe_gore_filtrele(tarih)
        return self.toplam_miktar_hesapla(hasatlar)

    #tarih aralığındaki toplam hasat miktarını hesaplar.
    def donemsel_hasat_miktari(self,baslangic,bitis):
        hasatlar = self.__repository.tarih_araligina_gore_filtrele(baslangic,bitis)
        return self.toplam_miktar_hesapla(hasatlar)

    #belirli bir aydaki toplam hasat miktarını hesaplar.
    def aylik_hasat_miktari(self,yil,ay):
        hasatlar =self.__repository.aya_gore_filtrele(yil,ay)
        return self.toplam_miktar_hesapla(hasatlar)

    #Aylık hasat raporunu oluşturur.
    def aylik_hasat_raporu(self,yil,ay):
        hasatlar = self.__repository.aya_gore_filtrele(yil,ay)
        toplam= self.toplam_miktar_hesapla(hasatlar)
        rapor ={
            'yil':yil,
            'ay':ay,
            'hasat_sayisi':len(hasatlar),
            'toplam_hasat_kg':toplam,
            'ortalama_hasat_kg':0
        }
        if len(hasatlar) >0:
            rapor['ortalama_hasat_kg'] =round(toplam/len(hasatlar),2)
        return rapor

    #depodaki sebze hasatlarını listeler.
    def depodaki_sebzeler(self):
        sonuc=[]
        for hasat in self.depodaki_hasatlar():
            if isinstance(hasat,SebzeHasadi):
                sonuc.append(hasat)
        return sonuc

    #sebzenin kalan raf ömrünü hesaplar
    def sebze_kalan_raf_omru(self,hasat_id):
        hasat= self.hasat_getir(hasat_id)
        if not isinstance(hasat,SebzeHasadi):
            raise TypeError('Hasat sebze türünden olmalıdır.')
        gecen_gun=hasat.hasattan_gecen_gun()
        return hasat.kalan_raf_omru(gecen_gun)

    #raf ömrü dolmuş sebzeleri listler
    def raf_omru_dolan_sebzeler(self):
        sonuc=[]
        for hasat in self.depodaki_sebzeler():
            if self.sebze_kalan_raf_omru(hasat.hasat_id)==0:
                sonuc.append(hasat)
        return sonuc

    #raf ömrü bitmek üzere olan sebzeleri listeler.
    def riskli_sebzeler(self,gun_siniri=3):
        if type(gun_siniri) is not int:
            raise TypeError('gün sınırı tam sayı olmalıdır.')
        if gun_siniri <=0:
            raise ValueError('gün sınırı pozitif olmalıdır.')

        sonuc=[]
        for hasat in self.depodaki_sebzeler():
            kalan= self.sebze_kalan_raf_omru(hasat.hasat_id)
            if 0<kalan<= gun_siniri:
                sonuc.append(hasat)
        return sonuc

    #raf ömrü dolan ve riskli sebzelerin toplam miktarını hesaplar.
    def raf_omru_dolan_miktar(self):
        hasatlar = self.raf_omru_dolan_sebzeler()
        return self.toplam_miktar_hesapla(hasatlar)

    def riskli_sebze_miktari(self,gun_siniri=3):
        hasatlar = self.riskli_sebzeler(gun_siniri)
        return self.toplam_miktar_hesapla(hasatlar)

    #ortalama hasat miktarını hesaplar.
    def ortalama_hasat_miktari(self):
        hasatlar= self.__repository.tum_kayitlar()
        if len(hasatlar)==0:
            return 0
        toplam=self.toplam_miktar_hesapla(hasatlar)
        return round (toplam / len(hasatlar),2)

    #en yüksek miktarlı hasat kaydını döndürür.
    def en_buyuk_hasat(self):
        hasatlar=self.__repository.miktara_gore_sirala(True)
        if len (hasatlar) == 0:
            return None
        return hasatlar[0]

    #En düşük miktarlı hasat kaydını döndürür.
    def en_kucuk_hasat(self):
        hasatlar=self.__repository.miktara_gore_sirala()
        if len(hasatlar) == 0:
            return None
        return hasatlar[0]

    #ürünlere göre toplam hasat miktarını hesaplar.
    def urun_bazli_hasat_raporu(self):
        rapor={}
        for hasat in self.__repository.tum_kayitlar():
            urun = hasat.urun_adi.casefold()
            if urun not in rapor:
                rapor[urun] =0
            rapor[urun] +=hasat.miktar_kg
        return rapor

    # Kalite seviyelerine göre toplam hasat miktarını hesaplar.
    def kalite_bazli_hasat_raporu(self):
        rapor = {}
        for kalite in HasatTemel.kalite_seviyeleri():
            hasatlar = self.kaliteye_gore_hasatlar(kalite)
            rapor[kalite] = self.toplam_miktar_hesapla(hasatlar)
        return rapor

    # Her parselin toplam hasat miktarını hesaplar.
    def parsel_bazli_hasat_raporu(self):
        rapor = {}
        for hasat in self.__repository.tum_kayitlar():
            parsel = hasat.parsel_id
            if parsel not in rapor:
                rapor[parsel] = 0
            rapor[parsel] += hasat.miktar_kg
        return rapor

    

    





        
    


    

    

    

    

        

