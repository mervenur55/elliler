import unittest

from app.modules.module_3.base import HasatTemel
from app.modules.module_3.implementations import TahilHasadi, SebzeHasadi, MeyveHasadi, HasatServisi
from app.modules.module_3.repository import HasatRepository
from datetime import date, timedelta

#hasat sınıflarının özelliklerini ve doğrulamalarını test eder.
class HasatTestleri(unittest.TestCase):

    #Tahıl hasadının doğru oluşturduğunu kontrol eder.
    def test_tahil_hasadi(self):
        hasat=TahilHasadi(1,1,'buğday',500,'A',12)
        self.assertEqual(hasat.hasat_id,1)
        self.assertEqual(hasat.parsel_id,1)
        self.assertEqual(hasat.urun_adi,'buğday')
        self.assertEqual(hasat.miktar_kg,500)
        self.assertEqual(hasat.kalite,'A')
        self.assertEqual(hasat.nem_orani,12)
        self.assertEqual(hasat.durum,'recorded')

    #sebze hasadının özelliklerini kontrol eder
    def test_sebze_hasadi(self):
        hasat=SebzeHasadi(2,1,'domates',300,'B',10)
        self.assertEqual(hasat.urun_adi,'domates')
        self.assertEqual(hasat.raf_omru,10)
        self.assertEqual(hasat.miktar_kg,300)

    #meyve hasadının özelliklerini kontrol eder
    def test_meyve_hasadi(self):
        hasat=MeyveHasadi(3,2,'elma',250,'A',80)
        self.assertEqual(hasat.urun_adi,'elma')
        self.assertEqual(hasat.kalibre,80)
        self.assertEqual(hasat.miktar_kg,250)

    #negatif hasat miktarının redddedildiğini kontrol eder.
    def test_gecersiz_miktar(self):
        with self.assertRaises(ValueError):
            TahilHasadi(1,1,'buğday',-500,'A',12)

    #geçersiz kalite seviyesini kontrol eder.
    def test_gecersiz_kalite(self):
        with self.assertRaises(ValueError):
            TahilHasadi(1,1,'buğday',500,'D',12)

    #geçersiz nem oranını kontrol eder.
    def test_gecersiz_nem(self):
        with self.assertRaises(ValueError):
            TahilHasadi(1,1,'buğday',500,'A',120)

    #negatif raf ömrünün reddedildiğini kontrol eder.
    def test_gecersiz_raf_omru(self):
        with self.assertRaises(ValueError):
            SebzeHasadi(2,1,'domates',300,'B',-5)

    #geçersiz kalibre değerini kontrol eder
    def test_gecersiz_kalibre(self):
        with self.assertRaises(ValueError):
            MeyveHasadi(3,2,'elma',250,'A',0)

    #kilogramdan tona dönüşümü kontrol eder.
    def test_ton_donusumu(self):
        self.assertEqual(HasatTemel.tona_donustur(2500),2.5)

    #hasat veriminin doğru hesaplandığını kontrol eder
    def test_verim_hesaplama(self):
        self.assertEqual(HasatTemel.verim_hesapla(500,10),50)

#repository  test eder
class RepositoryTestleri(unittest.TestCase):

    #her test öncesinde yeni repository oluşturur
    def setUp(self):
       self.repo=HasatRepository()
       self.h1=TahilHasadi(1,1,'buğday',500,'A',12)
       self.h2=SebzeHasadi(2,1,'domates',300,'B',10)
       self.repo.ekle(self.h1)
       self.repo.ekle(self.h2)

    #kayıt ekleme işlemini kontrol eder.
    def test_kayit_ekleme(self):
        self.assertEqual(self.repo.kayit_sayisi(),2)
        self.assertTrue(self.repo.kayit_var_mi(1))

    #ID ile kayıt bulmayı kontrol eder
    def test_id_ile_bulma(self):
        sonuc=self.repo.id_ile_bul(1)
        self.assertIs(sonuc,self.h1)

    # kayıt silme işlemini kontrol eder.
    def test_kayit_silme(self):
        self.repo.sil(1)
        self.assertEqual(self.repo.kayit_sayisi(),1)
        self.assertFalse(self.repo.kayit_var_mi(1))

    #aynı id ile tekrar kayıt eklenmesini kontrol eder.
    def test_tekrar_kayit(self):
        with self.assertRaises(ValueError):
            self.repo.ekle(self.h1)

    #olmayan bir kaydın aramasını kontrol eder.
    def test_olmayan_kayit(self):
        with self.assertRaises(KeyError):
            self.repo.id_ile_bul(99)

    #ürün adına göre filtrelemeyi kontrol eder.
    def test_urun_filtreleme(self):
        sonuc=self.repo.urune_gore_filtrele('buğday')
        self.assertEqual(len(sonuc),1)
        self.assertIs(sonuc[0],self.h1)

    #duruma göre filtrelemeyi kontrol eder
    def test_durum_filtreleme(self):
        self.h1.durum ='stored'
        self.repo.guncelle(self.h1)
        sonuc=self.repo.duruma_gore_filtrele('stored')
        self.assertEqual(len(sonuc),1)
        self.assertIs(sonuc[0],self.h1)

    #kaliteye göre giltrelemeyi kontrol eder.
    def test_kalite_filtreleme(self):
        sonuc = self.repo.kaliteye_gore_filtrele('A')
        self.assertEqual(len(sonuc),1)
        self.assertIs(sonuc[0],self.h1)


#Hasat servisinin iş kurlallarını test eder.
class HasatServisiTestleri(unittest.TestCase):

    #her test öncesinde yeni servis oluşturur.
    def setUp(self):
        self.repo=HasatRepository()
        self.servis = HasatServisi(self.repo)
        self.h1 = self.servis.tahil_olustur(1,1,'buğday',500,'A',12)
        self.h2=self.servis.sebze_olustur(2,1,'domates',300,'B',10)
        self.h3=self.servis.meyve_olustur(3,2,'elma',250,'A',80)


    #hasat kayıtlarının oluşturulmasını kontrol eder.
    def test_hasat_olusturma(self):
        self.assertEqual(self.repo.kayit_sayisi(),3)
        self.assertIs(self.servis.hasat_getir(1),self.h1)

    #hasadın depoya alınmasını kontrol eder.
    def test_depoya_alma(self):
        self.servis.depoya_al(1)
        self.assertEqual(self.h1.durum,'stored')

    #depodaki toplam miktarı kontrol eder.
    def test_toplam_stok(self):
        self.servis.depoya_al(1)
        self.servis.depoya_al(3)
        self.assertEqual(self.servis.toplam_stok(),750)

    #bozulmuş hasadın stoktan düşmesini kontrol eder.
    def test_bozulma_durumu(self):
        self.servis.depoya_al(1)
        self.servis.bozulmus_isaretle(1)
        self.assertEqual(self.h1.durum,'spoiled')
        self.assertEqual(self.servis.toplam_stok(),0)
        self.assertEqual(self.servis.toplam_bozulan_miktar(),500)

    #bozulmuş ürünün tekrar depolanmasını engeller.
    def test_bozulan_urun_depolama(self):
        self.servis.bozulmus_isaretle(2)
        with self.assertRaises(ValueError):
            self.servis.depoya_al(2)


    #satış sonrasında stok miktarını kontrol eder.
    def test_satis_yapma(self):
        self.servis.depoya_al(1)
        self.servis.satis_yap(1)
        self.assertEqual(self.h1.durum,'sold')
        self.assertEqual(self.servis.toplam_stok(),0)
        self.assertEqual(self.servis.toplam_satilan_miktar(),500)

    #parselin toplam hasat miktarını kontrol eder.
    def test_parsel_toplam_hasast(self):
        self.assertEqual(self.servis.parsel_toplam_hasat(1),800)

    #parselin verim reporunu kontrol eder.
    def test_parsel_verim_raporu(self):
        rapor= self.servis.parsel_verim_raporu(1,10)
        self.assertEqual(rapor['verim'],80)
        self.assertEqual(rapor['hasat_sayisi'],2)
        self.assertEqual(rapor['toplam_hasat_kg'],800)

#depo kapasitesi işlemlerini test eder.
class depoKapesiteTestleri(unittest.TestCase):

    #testler için örenek hasat kayıtları oluşturur.
    def setUp(self):
        self.repo = HasatRepository()
        self.servis =HasatServisi(self.repo)
        self.h1 = self.servis.tahil_olustur(1,1,'buğday',500,'A',12)
        self.h2=self.servis.sebze_olustur(2,1,'domates',300,'B',10)
        self.servis.kapasiteli_depolama(1,1000)

    #boş depo kapasitesini kontrol eder.
    def test_bos_kapasite(self):
        self.assertEqual(self.servis.bos_depo_kapasitesi(1000),500)

    #depo doluluk oranını kontrol eder
    def test_doluluk_orani(self):
        self.assertEqual(self.servis.depo_doluluk_orani(1000),50)

    #deponun doluluk durumunu konrtrol eder.
    def test_depo_dolu_mu(self):
        self.assertFalse(self.servis.depo_dolu_mu(1000))
        self.assertTrue(self.servis.depo_dolu_mu(500))

    #ürünün depoya sığıp sığmadığını kontrol eder.
    def test_depoya_sigma(self):
        self.assertTrue(self.servis.depoya_sigar_mi(2,1000))
        self.assertFalse(self.servis.depoya_sigar_mi(2,600))

    #kapasite aşımını kontrol eder.
    def test_kapasite_asimi(self):
        with self.assertRaises(ValueError):
            self.servis.kapasiteli_depolama(2,600)
        self.assertEqual(self.h2.durum,'recorded')

    #geçersiz kapasite değerini kontrol eder.
    def test_gecersiz_kapasite(self):
        with self.assertRaises(ValueError):
            self.servis.kapasite_kontrolu(-100)

    #kapasiteye uygun depolamayı kontrol eder.
    def test_kapasiteli_depolama(self):
        self.servis.kapasiteli_depolama(2,1000)
        self.assertEqual(self.servis.toplam_stok(),800)

    #depo kapasite raporunu kontrol eder.
    def test_kapasite_raporu(self):
        rapor= self.servis.depo_kapasite_raporu(1000)
        self.assertEqual(rapor['mevcut_stok'],500)
        self.assertEqual(rapor['bos_kapasite'],500)
        self.assertEqual(rapor['doluluk_orani'],50)
        self.assertFalse(rapor['depo_dolu_mu'])

#hasat tarihi işlemlerini test eder.
class HasatTarihiTestleri(unittest.TestCase):

    #Testler için örnek hasat kayıtları oluşturur.
    def setUp(self):
        self.repo = HasatRepository()
        self.servis = HasatServisi(self.repo)
        self.h1=self.servis.tahil_olustur(1,1,'buğday',500,'A',12)
        self.h2=self.servis.sebze_olustur(2,1,'domates',300,'B',10)
        self.h2.hasat_tarihi = date(2026,11,15)

    #Varsayılan hasat tarihini test eder.
    def test_varsayılan_tarih(self):
        self.assertEqual(self.h1.hasat_tarihi,date.today())

    #gelecekteki tarihlerin reddedilmesini test eder.
    def test_gelecek_tarih(self):
        with self.assertRaises(ValueError):
            self.h1.hasat_tarihi =date.today()+ timedelta(days=1)

    #geçersiz tarih türünü test eder.
    def test_gecersiz_tarih_turu(self):
        with self.assertRaises(TypeError):
            self.h1.hasat_tarihi='2026-12-09'

    #hasatan itibaren gçen günleri test eder.
    def test_gecen_gun(self):
        self.h1.hasat_tarihi=date.today()-timedelta(days=5)
        self.assertEqual(self.h1.hasattan_gecen_gun(),5)

    #Tarihe göre filtrelemyi test eder.
    def test_tarih_filtreleme(self):
        sonuc= self.repo.tarihe_gore_filtrele(date(2026,11,15))
        self.assertEqual(len(sonuc),1)
        self.assertIs(sonuc[0],self.h2)

    #tarih aralığındaki hasat miktarını test eder.
    def test_donemsel_hast(self):
        sonuc= self.servis.donemsel_hasat_miktari(date(2026,11,1), date.today())
        self.assertEqual(sonuc,800)

    #hatalı tarih aralığını test eder.
    def test_gecersiz_tarih_araligi(self):
        with self.assertRaises(ValueError):
            self.repo.tarih_araligina_gore_filtrele(date.today(),date(2026,11,1))

    #aylık hasat miktarını test eder.
    def test_aylik_hasat(self):
        self.assertEqual(self.servis.aylik_hasat_miktari(2026,11),300)

    #geçersiz ay değerini test eder.
    def test_gecersiz_ay(self):
        with self.assertRaises(ValueError):
            self.repo.aya_gore_filtrele(2026,13)

    #aylık hasat raporunu test eder.
    def test_aylik_rapor(self):
        rapor= self.servis.aylik_hasat_raporu(2026,11)
        self.assertEqual(rapor['hasat_sayisi'],1)
        self.assertEqual(rapor['toplam_hasat_kg'],300)
        self.assertEqual(rapor['ortalama_hasat_kg'],300)

#sebzelerin raf ömrü işlemlerini test eder.
class RafOmruTestleri(unittest.TestCase):

    #Testler i.in örnek sebze kaydı
    def setUp(self):
        self.repo=HasatRepository()
        self.servis=HasatServisi(self.repo)
        self.h1=self.servis.sebze_olustur(1,1,'domates',300,'A',10)
        self.h2=self.servis.sebze_olustur(2,1,'biber',200,'B',5)
        self.h3=self.servis.sebze_olustur(3,2,'salatalık',150,'A',15)
        self.h1.hasat_tarihi = date.today() - timedelta(days=8)
        self.h2.hasat_tarihi=date.today() -timedelta(days=5)
        self.servis.depoya_al(1)
        self.servis.depoya_al(2)
        self.servis.depoya_al(3)

    #depodaki sebze sayısını kontrol eder.
    def test_depodaki_sebze(self):
        self.assertEqual(len(self.servis.depodaki_sebzeler()),3)

    #kalan raf ömrünü kontrol eder.
    def test_kalan_raf_omru(self):
        self.assertEqual(self.servis.sebze_kalan_raf_omru(1),2)

    #raf  ömrü dolan sebzeleri kontrol eder.
    def test_raf_omru_dolan(self):
        sonuc=self.servis.raf_omru_dolan_sebzeler()
        self.assertEqual(len(sonuc),1)
        self.assertIs(sonuc[0],self.h2)

    #riskli sebzeleri kontrol eder.
    def test_riskli_sebze(self):
        sonuc=self.servis.riskli_sebzeler()
        self.assertEqual(len(sonuc),1)
        self.assertIs(sonuc[0],self.h1)

    #riski sebzelerin miktarını kontrol eder.
    def test_riskli_miktar(self):
        self.assertEqual(self.servis.riskli_sebze_miktari(),300)

    #raf ömrü dolan sebzelerin miktarını kontrol eder.
    def test_raf_omru_dolan_miktar(self):
        self.assertEqual(self.servis.raf_omru_dolan_miktar(),200)

    #negatif gün sınırını kontrol eder.
    def test_gecersiz_gun_siniri(self):
        with self.assertRaises(ValueError):
            self.servis.riskli_sebzeler(-3)

    #sebze dışındaki hasat türlerini kontrol ederç
    def test_baska_hasat_turu(self):
        self.servis.tahil_olustur(4,1,'buğday',500,'A',12)
        with self.assertRaises(TypeError):
            self.servis.sebze_kalan_raf_omru(4)

#hasat arama ve sıralama işlemlerini test eder.
class HasatIstatistikTestleri(unittest.TestCase):

    #örnek hasat kayıtlarını oluşturur.
    def setUp(self):
        self.repo=HasatRepository()
        self.servis =HasatServisi(self.repo)
        self.h1= self.servis.tahil_olustur(1,1,'buğday',500,'A',12)
        self.h2=self.servis.sebze_olustur(2,1,'domates',300,'B',10)
        self.h3=self.servis.meyve_olustur(3,2,'elma',250,'A',80)
        self.h2.hasat_tarihi = date.today() -timedelta(days=5)

    #ürün adına göre aramayı test eder.
    def test_hasat_arama(self):
        sonuc= self.repo.hasat_ara('dom')
        self.assertEqual(len(sonuc),1)
        self.assertIs(sonuc[0],self.h2)

    #bulunamayan ürünleri test eder.
    def test_bos_arama(self):
        with self.assertRaises(ValueError):
            self.repo.hasat_ara('')

    #artan miktar sıralmasını test eder.
    def test_artan_siralama(self):
        sonuc= self.repo.miktara_gore_sirala()
        self.assertIs(sonuc[0],self.h3)
        self.assertIs(sonuc[-1],self.h1)

    #azalan miktar sırlamasını test eder.
    def test_azalan_siralama(self):
        sonuc=self.repo.miktara_gore_sirala(True)
        self.assertIs(sonuc[0],self.h1)
        self.assertIs(sonuc[-1],self.h3)

    #tarihe göre sıralamayı test eder.
    def test_tarih_siralama(self):
        sonuc=self.repo.tarihe_gore_sirala()
        self.assertIs(sonuc[0],self.h2)

    #ürün adına göre sıralamayı test eder.
    def test_urun_siralama(self):
        sonuc= self.repo.urun_adina_gore_sirala()
        self.assertIs(sonuc[0], self.h1)
        self.assertIs(sonuc[-1], self.h3)

    #ortalama hasat miktarını test eder.
    def test_ortalama_hasat(self):
        self.assertEqual(self.servis.ortalama_hasat_miktari(),350)

    #en büyük hasatı test eder.
    def test_en_buyuk_hasat(self):
        self.assertIs(self.servis.en_buyuk_hasat(),self.h1)

    #en küçük hasadı test eder.
    def test_en_kucuk_hasat(self):
        self.assertIs(self.servis.en_kucuk_hasat(),self.h3)

    #ürün bazlı raporu test eder.
    def test_urun_bazli_rapor(self):
        rapor=self.servis.urun_bazli_hasat_raporu()
        self.assertEqual(rapor['buğday'],500)
        self.assertEqual(rapor['domates'],300)
        self.assertEqual(rapor['elma'],250)

    #kalite bazlı raporu test eder.
    def test_kalite_bazli_rapor(self):
        rapor=self.servis.kalite_bazli_hasat_raporu()
        self.assertEqual(rapor['A'],750)
        self.assertEqual(rapor['B'],300)
        self.assertEqual(rapor['C'],0)

    #parsel bazlı raporu test eder.
    def test_parsel_bazli_rapor(self):
        rapor= self.servis.parsel_bazli_hasat_raporu()
        self.assertEqual(rapor[1],800)
        self.assertEqual(rapor[2],250)



