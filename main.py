from app.modules.module_1.implementations import ParselServisi,TahilParseli
from app.modules.module_1.repository import ParselDeposu
from app.modules.module_3.implementations import HasatServisi
from app.modules.module_3.repository import HasatRepository

# Parselde yetişen ürünü hasat modülüne kaydeder.
def run_demo():
    parsel_servisi=ParselServisi(ParselDeposu())
    hasat_servisi=HasatServisi(HasatRepository())

    parsel=TahilParseli("P001", "Kuzey Tarlası",10,"Killi","Buğday",300)
    parsel_servisi.parsel_ekle(parsel)
    parsel_servisi.urun_ek(parsel.parsel_no, "Buğday")
    parsel_servisi.durum_guncelle(parsel.parsel_no, "buyuyor")
    parsel_servisi.durum_guncelle(parsel.parsel_no, "hasada_hazir")
    print("Hasat öncesi:", parsel.ozetle())
    print('beklenen hasat miktarı:', parsel.beklenen_verimi_hesapla(),'kg')

    # Hasat modülü için parsel numarasını sayısal kimlikle eşler.
    parsel_kimlikleri = {parsel.parsel_no: 1}

    # Örnek hasat ölçümlerini gerçek hasat servisine iletir.
    def hasat_kaydet(parsel_no,urun_adi):
        return hasat_servisi.tahil_olustur(
            hasat_id=1,
            parsel_id=parsel_kimlikleri[parsel_no],
            urun_adi=urun_adi,
            miktar_kg=2800,
            kalite="A",
            nem_orani=12,
        )
    
    hasat = parsel_servisi.hasadi_tamamla(parsel.parsel_no, hasat_kaydet)
    kayit = hasat_servisi.hasat_getir(hasat.hasat_id)
    print("Hasat kaydı:", kayit.hasat_id, kayit.urun_adi, kayit.miktar_kg, "kg")
    print("Hasat sonrası:", parsel.ozetle())

    #oluşturulan hasat kaydını depoya alır.
    print('\n---DEPO İŞLEMLERİ---')
    hasat_servisi.depoya_al(hasat.hasat_id)
    print('hasat durumu:',hasat.durum)
    print('toplam depo stoku:',hasat_servisi.toplam_stok(),'kg')
    print('A kalite ürün miktarı:',hasat_servisi.kalite_stok_miktari('A'),'kg')

    #depo kapasitesi ve doluluk durumunu gösterir.
    print('depo kapasitesi:',5000,'kg')
    print('boş kapasitesi:',hasat_servisi.bos_depo_kapasitesi(5000),'kg')
    print('depo doluluk oranı:%',hasat_servisi.depo_doluluk_orani(5000))

    #parselin gerçekleşen hasat verimini hesaplar.
    print('\n---VERİM RAPORU---')
    print('gerçekleşen verim:',hasat_servisi.parsel_verimi(hasat.parsel_id,parsel.alan_dekar),'kg/dekar')

if __name__ == "__main__":
    run_demo()