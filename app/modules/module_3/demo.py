from app.modules.module_3.implementations import HasatServisi
from app.modules.module_3.repository import HasatRepository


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

if __name__ == '__main__':
    demo()
    

