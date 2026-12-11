from .implementations import MeyveBahcesi, ParselServisi, SebzeParseli, TahilParseli, SeraParseli
from .repository import ParselDeposu


# Üç parsel türünün özetini ve beklenen verimini gösterir.
def parselleri_goster():
    parseller = [
        TahilParseli("P001", "Kuzey Tarlası", 12, "Killi", "Buğday", 400),
        SebzeParseli("P002", "Sebze Tarlası", 8, "Tınlı", 3, 600),
        MeyveBahcesi("P003", "Elma Bahçesi", 6, "Kumlu", 40, 25),
    ]

    for parsel in parseller:
        print(parsel.ozetle())
        print("Beklenen verim:", parsel.beklenen_verimi_hesapla(), "kg")

# Parselin ekimden örnek hasat kaydına kadar nasıl ilerlediğini gösterir.
def hasat_akisini_goster():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    parsel = TahilParseli("P001", "Kuzey Tarlası", 10, "Killi", "Buğday", 300)
    servis.parsel_ekle(parsel)

    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")
    print("Hasat öncesi:", parsel.ozetle())

# Parselin bilgilerini ve depo özetini hasattan önce gösterir.
    print("Durum geçmişi:", parsel.durum_gecmisi)
    print("Sözlük:", parsel.sozluge_cevir())
    print("Toplam beklenen verim:", servis.toplam_beklenen_verim(), "kg")
    print("Ürün sayıları:", servis.urun_sayilari())
    print("Depodaki parsel sayısı:", depo.sayi())

# Parsel numarası ve ürün adıyla örnek bir hasat kaydı oluşturur.
    def ornek_hasat_kaydi(parsel_no, urun_adi):
        return {"parsel_no": parsel_no, "urun_adi": urun_adi}

    kayit = servis.hasadi_tamamla("P001", ornek_hasat_kaydi)
    print("Örnek hasat kaydı:", kayit)
    print("Hasat sonrası:", parsel.ozetle())



# Parsel yönetiminin gelişmiş özelliklerini gösterir.
def ikinci_senaryo():
    print("\n===== PARSEL YÖNETİMİ İKİNCİ SENARYO =====")

    depo = ParselDeposu()
    servis = ParselServisi(depo)

    tahil = TahilParseli("P101", "Kuzey Tarlası", 12, "Killi", "Buğday", 400)
    sebze = SebzeParseli("P102", "Güney Bahçesi", 5, "Killi", 3, 600)
    meyve = MeyveBahcesi("P103", "Elma Bahçesi", 10, "Tınlı", 50, 30)
    sera = SeraParseli("P104", "Merkez Sera", 4, "Kumlu", 25, 800)

    parseller = [tahil, sebze, meyve, sera]

    for parsel in parseller:
        servis.parsel_ekle(parsel)

    print("\n--- Parsel Bilgileri ---")
    for parsel in parseller:
        print(parsel.ozetle())
        print("Beklenen verim:", parsel.beklenen_verimi_hesapla(), "kg")

    servis.urun_ek("P101", "Buğday")
    servis.urun_ek("P102", "Domates")
    servis.urun_ek("P103", "Elma")

    tahil.not_ekle("Toprak kontrol edildi.")
    sebze.not_ekle("Sulama gerekli.")
    meyve.not_ekle("Ağaçların bakımı yapıldı.")

    print("\n--- Parsel Notları ---")
    for parsel in parseller:
        print(parsel.ad, ":", parsel.notlari_getir())

    print("\n--- Ada Göre Arama ---")
    for parsel in depo.ada_gore_ara("Bahçe"):
        print(parsel.ozetle())

    print("\n--- Toprak Türleri ---")
    print(depo.toprak_turlerini_getir())

    print("\n--- Toprak Türüne Göre Gruplama ---")
    gruplar = servis.toprak_turune_gore_grupla()

    for toprak, grup in gruplar.items():
        print(toprak)
        for parsel in grup:
            print("  ", parsel.ad)

    print("\n--- Toplu Durum İlerletme ---")
    ilerleyenler = servis.toplu_durum_ilerlet(["P101", "P102"])

    for parsel in ilerleyenler:
        print(parsel.ozetle())

    print("\n--- Verim Karşılaştırması ---")
    karsilastirma = servis.verim_karsilastir("P101", "P102")

    for anahtar, deger in karsilastirma.items():
        print(anahtar, ":", deger)

    print("\n--- En Yüksek Beklenen Verime Sahip Parsel ---")
    en_verimli = servis.en_verimli_parsel()
    print(en_verimli.ad)
    print(en_verimli.beklenen_verimi_hesapla(), "kg")

    print("\n--- Arazi Kullanım Oranı ---")
    print("%", servis.kullanim_orani())

    print("\n--- Genel İstatistik Raporu ---")
    rapor = servis.istatistik_raporu()

    for anahtar, deger in rapor.items():
        print(anahtar, ":", deger)

    print("\n===== İKİNCİ SENARYO TAMAMLANDI ======")
# Demo çalıştırılınca üç örneği sırayla gösterir.
if __name__ == "__main__":
    parselleri_goster()
    hasat_akisini_goster()
    ikinci_senaryo()
          
   