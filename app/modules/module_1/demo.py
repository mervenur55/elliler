from .implementations import MeyveBahcesi, ParselServisi, SebzeParseli, TahilParseli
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


if __name__ == "__main__":
    parselleri_goster()
    hasat_akisini_goster()
   