from app.modules.module_3.implementations import HasatServisi
from app.modules.module_3.repository import HasatRepository
from datetime import date,timedelta


#hasat ve depo sisteminin çalışmasını gösterir.
def demo():
    repository =HasatRepository()
    servis = HasatServisi(repository)

    print('Hasat Ve Depo Yönetim Sistemi')
    h1= servis.tahil_olustur(1,1,'buğday',500,'A',12)
    h2=servis.sebze_olustur(2,1,'domates',300,'B',10)
    h3=servis.meyve_olustur(3,2,'elma',250,'A',80)

    print('\nHasat kayıtlar:')

    for hasat in repository.tum_kayitlar():
        print(hasat.urun_adi, hasat.miktar_kg,'kg')

    print('\nDepolama işlemleri:')
    servis.depoya_al(1)
    servis.depoya_al(2)
    servis.depoya_al(3)

    print('toplam stok:', servis.toplam_stok(),'kg')

    print('\nBozulma işlemi:')
    servis.bozulmus_isaretle(2)

    print('bozulan miktar:',servis.toplam_bozulan_miktar())
    print('güncel stok:',servis.toplam_stok())

    print('\nSatış işlemi:')
    servis.satis_yap(3)

    print('satılan miktar:',servis.toplam_satilan_miktar())
    print('kalan stok:',servis.toplam_stok())

    print('\nÇok biçimlilik - Depolama koşulları:')

    for hasat in repository.tum_kayitlar():
        print(hasat.urun_adi)
        print(hasat.depolama_kosullari())

    print('\nÇok biçimlilik - Kalite değerlendirmesi:')

    for hasat in repository.tum_kayitlar():
        print(hasat.kalite_degerlendir())

    print('\nÜrün bazlı stok raporu:' )
    print(servis.urun_bazli_stok_raporu())

    print('\nKalite bazlı stok raporu:')
    print(servis.kalite_bazli_stok_raporu())

    print('\nParsel verim raporu:')
    print(servis.parsel_verim_raporu(1,10))

    print('\nGenel depo raporu:')
    rapor=servis.genel_depo_raporu()

    for baslik,deger in rapor.items():
        print(baslik,':',deger)

    print('\nDepo kapasite raporu:')
    kapasite_raporu=servis.depo_kapasite_raporu(2000)
    for baslik,deger in kapasite_raporu.items():
        print(baslik,':',deger)

    print('\nTarih bazlı hasat işlemleri:')
    bugun=date.today()
    print('bugünkü hasat:',servis.gunluk_hasat_miktari(bugun))
    print('aylık rapor:',servis.aylik_hasat_raporu(bugun.year, bugun.month))

    print('\nSebze raf ömrü kontrolü:')
    h4= servis.sebze_olustur(4,2,'biber',150,'A',10)
    h4.hasat_tarihi=bugun- timedelta(days=8)
    servis.depoya_al(4)
    print('kalan raf ömrü:', servis.sebze_kalan_raf_omru(4))

    print('\nBozulma riski taşıyan sebzeler:')
    for hasat in servis.riskli_sebzeler():
        print(hasat.urun_adi, hasat.miktar_kg)

    print('\nHasat arama:')
    for hasat in repository.hasat_ara('elma'):
        print(hasat.urun_adi, hasat.miktar_kg)

    print('\nMiktara göre sıralama:')
    for hasat in repository.miktara_gore_sirala():
        print(hasat.urun_adi, hasat.miktar_kg)

    print('\nHasat istatistikleri:')
    print('Ortalama miktar:',servis.ortalama_hasat_miktari())
    print('en büyük hasat:',servis.en_buyuk_hasat().urun_adi)
    print('en küçük hasat:', servis.en_kucuk_hasat().urun_adi)

    print('\nÜrün bazlı hasat raporu:')
    for urun,miktar in servis.urun_bazli_hasat_raporu().items():
        print(urun,miktar)

    print('\nParsel bazlı hasat raporu:')
    for parsel,miktar in servis.parsel_bazli_hasat_raporu().items():
        print(parsel,miktar)

    print('\nKalite bazlı hasat raporu:')
    for kalite,miktar in servis.kalite_bazli_hasat_raporu().items():
        print(kalite,miktar)


if __name__ == '__main__':
    demo()


