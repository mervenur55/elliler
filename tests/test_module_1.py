import pytest
from app.modules.module_1.base import TemelParsel
from app.modules.module_1.implementations import TahilParseli, SebzeParseli, MeyveBahcesi, SeraParseli, ParselServisi
from app.modules.module_1.repository import ParselDeposu


# Test için 10 dekarlık bir tahıl parseli oluşturur.
def tahil_olustur():
    return TahilParseli("P001", "Kuzey Tarlası", 10, "Killi", "Buğday", 300)


# Test için 8 dekarlık bir sebze parseli oluşturur.
def sebze_olustur():
    return SebzeParseli("P002", "Sebze Tarlası", 8, "Tınlı", 3, 500)


# Test için 6 dekarlık bir meyve bahçesi oluşturur.
def meyve_olustur():
    return MeyveBahcesi("P003", "Elma Bahçesi", 6, "Kumlu", 40, 25)


# Test için 5 dekarlık bir sera parseli oluşturur.
def sera_olustur():
    return SeraParseli("P004", "Domates Serası", 5, "Killi", 25, 800)


# Yeni parselin bilgilerini ve boş durumunu denetler.
def test_parsel_olusturma():
    parsel = tahil_olustur()
    assert parsel.parsel_no == "P001"
    assert parsel.alan_dekar == 10
    assert parsel.durum == "empty"
    assert parsel.urun_adi is None


# Geçersiz alan değerlerinin reddedildiğini denetler.
def test_gecersiz_alan():
    for hatali_alan in (0, -5, "12", None, True, float("inf"), float("nan")):
        with pytest.raises(ValueError):
            TahilParseli("P001", "Test", hatali_alan, "Killi", "Buğday", 300)


# Soyut sınıftan doğrudan nesne üretilemediğini denetler.
def test_soyut_sinif_olusturulamaz():
    with pytest.raises(TypeError):
        TemelParsel("P001", "Test", 10, "Killi")


# Her türün beklenen verimi kendi yöntemiyle hesapladığını denetler.
def test_beklenen_verim_hesabi():
    assert tahil_olustur().beklenen_verimi_hesapla() == 3000
    assert sebze_olustur().beklenen_verimi_hesapla() == 4000
    assert meyve_olustur().beklenen_verimi_hesapla() == 1000


# Her türün özetinin kendine özgü olduğunu denetler.
def test_ozetle_her_tur_icin_farkli():
    assert tahil_olustur().ozetle() == "P001 | Kuzey Tarlası | 10 dekar | Boş"
    assert sebze_olustur().ozetle() == "P002 | Sebze Tarlası | 8 dekar | Boş | 3 günde bir sulanır"
    assert meyve_olustur().ozetle() == "P003 | Elma Bahçesi | 6 dekar | Boş | 40 ağaç"


# Aynı metodun farklı sınıflarda farklı sonuç verdiğini denetler.
def test_cok_bicimlilik():
    parseller = [tahil_olustur(), sebze_olustur(), meyve_olustur()]
    assert len({parsel.ozetle() for parsel in parseller}) == 3
    assert [parsel.beklenen_verimi_hesapla() for parsel in parseller] == [3000, 4000, 1000]


# Sebze parselinde geçersiz sulama ve verim değerlerini denetler.
def test_gecersiz_sebze_degerleri():
    with pytest.raises(ValueError):
        SebzeParseli("P002", "Test", 8, "Tınlı", 0, 500)
    with pytest.raises(ValueError):
        SebzeParseli("P002", "Test", 8, "Tınlı", 2.5, 500)
    with pytest.raises(ValueError):
        SebzeParseli("P002", "Test", 8, "Tınlı", 3, -1)


# Meyve bahçesinde geçersiz ağaç sayısı ve verim değerlerini denetler.
def test_gecersiz_meyve_degerleri():
    with pytest.raises(ValueError):
        MeyveBahcesi("P003", "Test", 6, "Kumlu", 0, 25)
    with pytest.raises(ValueError):
        MeyveBahcesi("P003", "Test", 6, "Kumlu", 10.5, 25)
    with pytest.raises(ValueError):
        MeyveBahcesi("P003", "Test", 6, "Kumlu", 40, float("nan"))


# Ürün eklenince durumun ekili olduğunu denetler.
def test_urun_ek_durumu_degistirir():
    parsel = tahil_olustur()
    parsel.urun_ek("Buğday")
    assert parsel.urun_adi == "Buğday"
    assert parsel.durum == "ekili"


# Dolu parsele ikinci bir ürün eklenemediğini denetler.
def test_dolu_parsele_urun_ekilemez():
    parsel = tahil_olustur()
    parsel.urun_ek("Buğday")
    with pytest.raises(ValueError):
        parsel.urun_ek("Arpa")


# Boş parsel adının reddedildiğini denetler.
def test_bos_parsel_adi_reddedilir():
    with pytest.raises(ValueError, match="Parsel adı"):
        TahilParseli("P001", "   ", 12, "Killi", "Buğday", 400)


# Boş ürün adı hata verirse parselin değişmediğini denetler.
def test_bos_urun_adi_durumu_degistirmez():
    parsel = tahil_olustur()
    with pytest.raises(ValueError, match="Ürün adı"):
        parsel.urun_ek("   ")
    assert parsel.urun_adi is None
    assert parsel.durum == "empty"


# Geçersiz durum atanınca hata verildiğini ve durumun korunduğunu denetler.
def test_gecersiz_durum_reddedilir():
    parsel = tahil_olustur()
    with pytest.raises(ValueError, match="Geçersiz durum"):
        parsel.durum = "abc"
    assert parsel.durum == "empty"


# Sınıf metodunun doğru alt sınıftan boş parsel ürettiğini denetler.
def test_bos_parsel_olustur_alt_sinifi_olusturur():
    parsel = TahilParseli.bos_parsel_olustur("P001", "Kuzey Tarlası", 12, "Killi", tahil_turu="Buğday", dekar_basina_verim_kg=400)
    assert isinstance(parsel, TahilParseli)
    assert parsel.durum == "empty"


# Sözlükten parsel oluşturulabildiğini denetler.
def test_sozlukten_parsel_olusturma():
    veriler = {"parsel_no": "P002", "ad": "Sebze Tarlası", "alan_dekar": 8, "toprak_turu": "Tınlı", "sulama_araligi_gun": 3, "dekar_basina_verim_kg": 600}
    parsel = SebzeParseli.sozlukten_parsel_olustur(veriler)
    assert isinstance(parsel, SebzeParseli)
    assert parsel.sulama_araligi_gun == 3
    assert parsel.beklenen_verimi_hesapla() == 4800


# Eksik bilgili sözlüğün reddedildiğini denetler.
def test_sozlukten_parsel_olustur_eksik_bilgi_reddedilir():
    with pytest.raises(ValueError):
        SebzeParseli.sozlukten_parsel_olustur({"parsel_no": "P002", "ad": "Sebze Tarlası"})


# Alan doğrulama ve dekardan metrekareye çevirmeyi denetler.
def test_alan_dogrulama_ve_donusum():
    assert TemelParsel.alan_gecerli_mi(12)
    assert not TemelParsel.alan_gecerli_mi(0)
    assert not TemelParsel.alan_gecerli_mi(-5)
    assert TemelParsel.dekari_metrekareye_cevir(12) == 12000
    with pytest.raises(ValueError):
        TemelParsel.dekari_metrekareye_cevir(-1)


# Depoya eklenen parselin bulunabildiğini denetler.
def test_depo_parsel_ekler_ve_bulur():
    depo = ParselDeposu()
    parsel = tahil_olustur()
    depo.ekle(parsel)
    assert depo.numaraya_gore_bul("P001") is parsel
    assert depo.tumunu_getir() == [parsel]


# Silinen parselin artık bulunamadığını denetler.
def test_depo_parseli_siler():
    depo = ParselDeposu()
    depo.ekle(tahil_olustur())
    depo.sil("P001")
    assert depo.tumunu_getir() == []
    with pytest.raises(ValueError, match="Parsel bulunamadı"):
        depo.numaraya_gore_bul("P001")


# Deponun parselleri duruma göre süzdüğünü denetler.
def test_depo_durumuna_gore_filtreler():
    depo = ParselDeposu()
    tahil = tahil_olustur()
    sebze = sebze_olustur()
    depo.ekle(tahil)
    depo.ekle(sebze)
    tahil.urun_ek("Buğday")
    assert depo.duruma_gore_filtrele("ekili") == [tahil]
    assert depo.duruma_gore_filtrele("empty") == [sebze]


# Parsel olmayan nesnenin depoya eklenemediğini denetler.
def test_depo_parsel_olmayan_nesneyi_reddeder():
    depo = ParselDeposu()
    with pytest.raises(ValueError, match="Yalnızca parsel"):
        depo.ekle("P001")


# Servisin parsel eklediğini ve getirdiğini denetler.
def test_servis_parsel_ekler_ve_getirir():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    assert servis.parsel_getir("P001") is parsel


# Durumun sırayla ilerlediğini denetler.
def test_servis_durumu_sirasiyla_gunceller():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")
    assert parsel.durum == "ekili"
    servis.durum_guncelle("P001", "buyuyor")
    assert parsel.durum == "buyuyor"
    servis.durum_guncelle("P001", "hasada_hazir")
    assert parsel.durum == "hasada_hazir"


# Boş parselin aşama atlayamadığını denetler.
def test_servis_bos_parselin_asama_atlamasini_reddeder():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    with pytest.raises(ValueError, match="Geçersiz durum geçişi"):
        servis.durum_guncelle("P001", "hasada_hazir")
    assert parsel.durum == "empty"


# Hasattan sonra parselin boşaldığını denetler.
def test_servis_hasat_sonrasi_parseli_bosaltir():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")
    servis.parseli_bosalt("P001")
    assert parsel.durum == "empty"
    assert parsel.urun_adi is None


# Ürüne göre parsel listelemeyi denetler.
def test_servis_urune_gore_parselleri_listeler():
    servis = ParselServisi(ParselDeposu())
    tahil = tahil_olustur()
    servis.parsel_ekle(tahil)
    servis.parsel_ekle(sebze_olustur())
    servis.urun_ek("P001", "Buğday")
    assert servis.urune_gore_listele("Buğday") == [tahil]
    assert servis.urune_gore_listele("Arpa") == []


# Toplam ekili alanın boş parselleri saymadığını denetler.
def test_servis_toplam_ekili_alani_hesaplar():
    servis = ParselServisi(ParselDeposu())
    servis.parsel_ekle(tahil_olustur())
    servis.parsel_ekle(sebze_olustur())
    assert servis.toplam_ekili_alan() == 0
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.urun_ek("P002", "Domates")
    assert servis.toplam_ekili_alan() == 18


# Boşaltılan parselin ekili alandan çıktığını denetler.
def test_servis_bosaltilan_parsel_ekili_alana_girmez():
    servis = ParselServisi(ParselDeposu())
    servis.parsel_ekle(tahil_olustur())
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")
    assert servis.toplam_ekili_alan() == 10
    servis.parseli_bosalt("P001")
    assert servis.toplam_ekili_alan() == 0


# Yalnızca hasada hazır parsellerin listelendiğini denetler.
def test_servis_yalnizca_hasada_hazir_parselleri_listeler():
    servis = ParselServisi(ParselDeposu())
    tahil = tahil_olustur()
    servis.parsel_ekle(tahil)
    servis.parsel_ekle(sebze_olustur())
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    assert servis.hasada_hazir_parselleri_listele() == []
    servis.durum_guncelle("P001", "hasada_hazir")
    assert servis.hasada_hazir_parselleri_listele() == [tahil]


# Hasat kaydı oluşunca parselin boşaldığını denetler.
def test_hasat_kaydi_olusturulunca_parsel_bosalir():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")

    # Hasat kaydı yerine geçen basit bir sözlük döndürür.
    def hasat_kaydet(parsel_no, urun_adi):
        return {"parsel_no": parsel_no, "urun_adi": urun_adi}

    kayit = servis.hasadi_tamamla("P001", hasat_kaydet)
    assert kayit == {"parsel_no": "P001", "urun_adi": "Buğday"}
    assert parsel.durum == "empty"
    assert parsel.urun_adi is None


# Hasat kaydı başarısız olursa parselin boşalmadığını denetler.
def test_hasat_kaydi_basarisizsa_parsel_bosalmaz():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")

    # Her çağrıldığında hata fırlatır.
    def hasat_kaydet(parsel_no, urun_adi):
        raise ValueError("Hasat kaydı oluşturulamadı.")

    with pytest.raises(ValueError, match="Hasat kaydı oluşturulamadı"):
        servis.hasadi_tamamla("P001", hasat_kaydet)
    assert parsel.durum == "hasada_hazir"
    assert parsel.urun_adi == "Buğday"


# Hazır olmayan parsel için hasat kaydının çağrılmadığını denetler.
def test_hazir_olmayan_parsel_icin_hasat_kaydi_cagrilmaz():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")

    # Çağrılırsa testi başarısız sayar.
    def hasat_kaydet(parsel_no, urun_adi):
        pytest.fail("Hasada hazır olmayan parsel için kayıt çağrıldı.")

    with pytest.raises(ValueError, match="Yalnızca hasada hazır"):
        servis.hasadi_tamamla("P001", hasat_kaydet)
    assert parsel.durum == "ekili"
    assert parsel.urun_adi == "Buğday"


# Sera sıcaklığını ve beklenen verimi denetler.
def test_sera_olusturma():
    sera = sera_olustur()
    assert sera.sera_sicakligi == 25
    assert sera.beklenen_verimi_hesapla() == 4000


# Sayı olmayan ve aralık dışındaki sıcaklıkları denetler.
def test_gecersiz_sera_sicakligi():
    for hatali in ("25", True, -11, 61):
        with pytest.raises(ValueError, match="Sera sıcaklığı"):
            SeraParseli("P004", "Domates Serası", 5, "Killi", hatali, 800)


# Sera dahil dört parsel türünün farklı özetler ürettiğini denetler.
def test_cok_bicimlilik_sera_dahil():
    parseller = [tahil_olustur(), sebze_olustur(), meyve_olustur(), sera_olustur()]
    assert len({parsel.ozetle() for parsel in parseller}) == 4


# Aynı toprak türündeki parsellerin alanlarının toplandığını denetler.
def test_toprak_turune_gore_toplam_alan():
    servis = ParselServisi(ParselDeposu())
    for parsel in (tahil_olustur(), sebze_olustur(), meyve_olustur(), sera_olustur()):
        servis.parsel_ekle(parsel)
    assert servis.toprak_turune_gore_toplam_alan("Killi") == 15
    assert servis.toprak_turune_gore_toplam_alan("Çakıllı") == 0


# Her durumdaki parsel sayısını ve boş grupların sıfır kaldığını denetler.
def test_duruma_gore_sayilar():
    servis = ParselServisi(ParselDeposu())
    servis.parsel_ekle(tahil_olustur())
    servis.parsel_ekle(sera_olustur())
    servis.urun_ek("P001", "Buğday")
    assert servis.duruma_gore_sayilar() == {"empty": 1, "ekili": 1, "buyuyor": 0, "hasada_hazir": 0}


# Parsellerin alanlarına göre büyükten küçüğe sıralandığını denetler.
def test_alana_gore_sirala():
    servis = ParselServisi(ParselDeposu())
    sera = sera_olustur()
    tahil = tahil_olustur()
    sebze = sebze_olustur()
    for parsel in (sera, tahil, sebze):
        servis.parsel_ekle(parsel)
    assert servis.alana_gore_sirala() == [tahil, sebze, sera]


# Alt ve üst sınırdaki parsellerin de filtreye dahil olduğunu denetler.
def test_alan_araligina_gore_filtrele():
    depo = ParselDeposu()
    tahil = tahil_olustur()
    sebze = sebze_olustur()
    for parsel in (tahil, sebze, meyve_olustur()):
        depo.ekle(parsel)
    assert depo.alan_araligina_gore_filtrele(8, 10) == [tahil, sebze]
    assert depo.alan_araligina_gore_filtrele(11, 12) == []


# Alt sınır üst sınırdan büyükse hata verildiğini denetler.
def test_gecersiz_alan_araligi():
    depo = ParselDeposu()
    with pytest.raises(ValueError, match="En az alan"):
        depo.alan_araligina_gore_filtrele(12, 8)

# Boş depoda sıfır, parsel ekleyince bir bekliyoruz.
def test_depo_sayisi():
    depo = ParselDeposu()
    assert depo.sayi() == 0
    depo.ekle(tahil_olustur())
    assert depo.sayi() == 1


# Eklenen numara var, eklenmeyen numara yok olmalı.
def test_depo_var_mi():
    depo = ParselDeposu()
    depo.ekle(tahil_olustur())
    assert depo.var_mi("P001") is True
    assert depo.var_mi("P999") is False


# Numaralar eklenme sırasından bağımsız olarak sıralı gelmeli.
def test_depo_numaralari_sirali():
    depo = ParselDeposu()
    depo.ekle(meyve_olustur())
    depo.ekle(tahil_olustur())
    assert depo.numaralari_getir() == ["P001", "P003"]


# Boş numara sorgulanınca hata bekliyoruz.
def test_depo_var_mi_bos_numara():
    depo = ParselDeposu()
    with pytest.raises(ValueError):
        depo.var_mi("   ")

# Üç parselin beklenen verimleri toplanmalı.
def test_servis_toplam_beklenen_verim():
    servis = ParselServisi(ParselDeposu())
    servis.parsel_ekle(tahil_olustur())
    servis.parsel_ekle(sebze_olustur())
    servis.parsel_ekle(meyve_olustur())
    assert servis.toplam_beklenen_verim() == 8000


# Buğday iki parselde, domates bir parselde sayılmalı.
def test_servis_urun_sayilari():
    servis = ParselServisi(ParselDeposu())
    servis.parsel_ekle(tahil_olustur())
    servis.parsel_ekle(sebze_olustur())
    servis.parsel_ekle(meyve_olustur())
    servis.urun_ek("P001", "Buğday")
    servis.urun_ek("P002", "Domates")
    servis.urun_ek("P003", "Buğday")
    assert servis.urun_sayilari() == {"Buğday": 2, "Domates": 1}

# Sözlükte parselin bütün ortak bilgileri olmalı.
def test_sozluge_cevir():
    sozluk = tahil_olustur().sozluge_cevir()
    assert sozluk == {
        "parsel_no": "P001",
        "ad": "Kuzey Tarlası",
        "alan_dekar": 10,
        "toprak_turu": "Killi",
        "durum": "empty",
        "urun_adi": None,
    }


# str() her parsel türünde o türün kendi özetini vermeli.
def test_str_ozeti_dondurur():
    for olustur in (tahil_olustur, sebze_olustur, meyve_olustur, sera_olustur):
        parsel = olustur()
        assert str(parsel) == parsel.ozetle()

# Sözlükte parselin temel bilgileri olmalı.
def test_sozluge_cevir():
    sozluk = tahil_olustur().sozluge_cevir()
    assert sozluk["parsel_no"] == "P001"
    assert sozluk["alan_dekar"] == 10
    assert sozluk["durum"] == "empty"
    assert sozluk["urun_adi"] is None


# str() parselin özetini döndürmeli.
def test_str_ozeti_dondurur():
    parsel = sebze_olustur()
    assert str(parsel) == parsel.ozetle()
# Geçersiz alan değerlerinin hepsi hata vermeli.
@pytest.mark.parametrize("hatali_alan", [0, -5, "12", None, True, float("inf"), float("nan")])
def test_gecersiz_alan_parametreli(hatali_alan):
    with pytest.raises(ValueError):
        SeraParseli("P004", "Test", hatali_alan, "Killi", 25, 800)


# Seraya geçersiz verim girince hata bekliyoruz.
@pytest.mark.parametrize("hatali_verim", [0, -1, "800", None, float("nan")])
def test_gecersiz_sera_verimi(hatali_verim):
    with pytest.raises(ValueError):
        SeraParseli("P004", "Test", 5, "Killi", 25, hatali_verim)


# Meyve bahçesine geçersiz ağaç sayısı girince hata bekliyoruz.
@pytest.mark.parametrize("hatali_sayi", [0, -3, 2.5, "40", True])
def test_gecersiz_agac_sayisi(hatali_sayi):
    with pytest.raises(ValueError):
        MeyveBahcesi("P003", "Test", 6, "Kumlu", hatali_sayi, 25)
# Parsel ilerledikçe durumlar sırayla kaydedilmeli.
def test_durum_gecmisi():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    assert parsel.durum_gecmisi == ["empty"]

    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")

    assert parsel.durum_gecmisi == ["empty", "ekili", "buyuyor", "hasada_hazir"]


# Geçersiz durum atanınca geçmiş değişmemeli.
def test_gecersiz_durum_gecmisi_bozmaz():
    parsel = tahil_olustur()
    with pytest.raises(ValueError):
        parsel.durum = "abc"
    assert parsel.durum_gecmisi == ["empty"]


# Dışarıya verilen kopya değiştirilse bile geçmiş korunmalı.
def test_durum_gecmisi_disaridan_degistirilemez():
    parsel = tahil_olustur()
    parsel.durum_gecmisi.append("abc")
    assert parsel.durum_gecmisi == ["empty"]

# Aynı numaralı iki parsel eşit sayılmalı.
def test_ayni_numarali_parseller_esit():
    assert tahil_olustur() == tahil_olustur()
    assert tahil_olustur() != sebze_olustur()


# Parsel başka türdeki bir nesneyle eşit olmamalı.
def test_parsel_baska_nesneyle_esit_degil():
    assert tahil_olustur() != "P001"


# Eşit parseller kümede tek eleman olarak sayılmalı.
def test_esit_parseller_kumede_tek_sayilir():
    assert len({tahil_olustur(), tahil_olustur(), sebze_olustur()}) == 2


# repr sınıf adını ve numarayı göstermeli.
def test_repr_sinif_adi_ve_numara():
    assert repr(tahil_olustur()) == "TahilParseli('P001')"

# Tahıl parselinin sözlük bilgilerini kontrol eder.
def test_tahil_sozluge_cevir():
    parsel = TahilParseli("P001", "Tarla", 12, "Killi", "Buğday", 400)
    sozluk = parsel.sozluge_cevir()
    assert sozluk["tur"] == "TahilParseli"
    assert sozluk["tahil_turu"] == "Buğday"
    assert sozluk["dekar_basina_verim_kg"] == 400


# Sebze parselinin sözlük bilgilerini kontrol eder.
def test_sebze_sozluge_cevir():
    parsel = SebzeParseli("P002", "Bahçe", 5, "Killi", 3, 600)
    sozluk = parsel.sozluge_cevir()
    assert sozluk["tur"] == "SebzeParseli"
    assert sozluk["sulama_araligi_gun"] == 3
    assert sozluk["dekar_basina_verim_kg"] == 600


# Meyve bahçesinin sözlük bilgilerini kontrol eder.
def test_meyve_sozluge_cevir():
    parsel = MeyveBahcesi("P003", "Bahçe", 10, "Tınlı", 50, 30)
    sozluk = parsel.sozluge_cevir()
    assert sozluk["tur"] == "MeyveBahcesi"
    assert sozluk["agac_sayisi"] == 50
    assert sozluk["agac_basina_verim_kg"] == 30


# Sera parselinin sözlük bilgilerini kontrol eder.
def test_sera_sozluge_cevir():
    parsel = SeraParseli("P004", "Sera", 4, "Tınlı", 25, 800)
    sozluk = parsel.sozluge_cevir()
    assert sozluk["tur"] == "SeraParseli"
    assert sozluk["sera_sicakligi"] == 25
    assert sozluk["dekar_basina_verim_kg"] == 800

# İki parselin durumunun birlikte ilerlediğini kontrol eder.
def test_toplu_durum_ilerlet():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    p1 = tahil_olustur()
    p2 = sebze_olustur()

    depo.ekle(p1)
    depo.ekle(p2)

    servis.urun_ek(p1.parsel_no, "Buğday")
    servis.urun_ek(p2.parsel_no, "Domates")

    servis.toplu_durum_ilerlet([p1.parsel_no, p2.parsel_no])

    assert p1.durum == "buyuyor"
    assert p2.durum == "buyuyor"


# Boş parselin durumunun ilerletilemediğini kontrol eder.
def test_toplu_durum_ilerlet_hata():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    parsel = tahil_olustur()
    depo.ekle(parsel)

    with pytest.raises(ValueError):
        servis.toplu_durum_ilerlet([parsel.parsel_no])
# Parsellerin toprak türlerine göre gruplandığını kontrol eder.
def test_toprak_turune_gore_grupla():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    p1 = tahil_olustur()
    p2 = sebze_olustur()

    depo.ekle(p1)
    depo.ekle(p2)

    gruplar = servis.toprak_turune_gore_grupla()

    assert p1 in gruplar[p1.toprak_turu]
    assert p2 in gruplar[p2.toprak_turu]


# Boş deponun boş sözlük döndürdüğünü kontrol eder.
def test_bos_depo_gruplama():
    depo = ParselDeposu()
    servis = ParselServisi(depo)

    assert servis.toprak_turune_gore_grupla() == {}
# Parselin adına göre bulunabildiğini kontrol eder.
def test_ada_gore_ara():
    depo = ParselDeposu()
    parsel = tahil_olustur()
    depo.ekle(parsel)
    sonuc = depo.ada_gore_ara(parsel.ad)
    assert parsel in sonuc
# Büyük ve küçük harf farkının aramayı etkilemediğini kontrol eder.
def test_ada_gore_ara_buyuk_harf():
    depo = ParselDeposu()
    parsel = tahil_olustur()
    depo.ekle(parsel)
    assert parsel in depo.ada_gore_ara(parsel.ad.upper())
# Eşleşmeyen aramanın boş liste döndürdüğünü kontrol eder.
def test_ada_gore_ara_bulunamadi():
    depo = ParselDeposu()
    depo.ekle(tahil_olustur())
    assert depo.ada_gore_ara("xyz123") == []
# Geçersiz arama metinlerinde hata verilmesini kontrol eder.
@pytest.mark.parametrize("parca", ["", "   ", None, 123])
def test_ada_gore_ara_gecersiz(parca):
    depo = ParselDeposu()
    with pytest.raises(ValueError):
        depo.ada_gore_ara(parca)
# Toprak türlerinin tekrarsız ve sıralı geldiğini kontrol eder.
def test_toprak_turlerini_getir():
    depo = ParselDeposu()
    p1 = tahil_olustur()
    p2 = sebze_olustur()
    depo.ekle(p1)
    depo.ekle(p2)
    beklenen = sorted({p1.toprak_turu, p2.toprak_turu})
    assert depo.toprak_turlerini_getir() == beklenen
# Boş deponun boş liste döndürdüğünü kontrol eder.
def test_bos_depo_toprak_turleri():
    depo = ParselDeposu()
    assert depo.toprak_turlerini_getir() == []
# Yeni oluşturulan parselin notlarının boş olduğunu kontrol eder.
def test_baslangicta_notlar_bos():
    parsel = tahil_olustur()
    assert parsel.notlari_getir() == []


# Parsele birden fazla not eklenmesini kontrol eder.
def test_parsele_not_ekle():
    parsel = tahil_olustur()
    parsel.not_ekle("Toprak kontrol edildi.")
    parsel.not_ekle("Gübreleme yapıldı.")
    assert parsel.notlari_getir() == [
        "Toprak kontrol edildi.",
        "Gübreleme yapıldı."
    ]


# Notun başındaki ve sonundaki boşlukların silinmesini kontrol eder.
def test_not_bosluklarini_temizle():
    parsel = tahil_olustur()
    parsel.not_ekle("  Sulama gerekli.  ")
    assert parsel.notlari_getir() == ["Sulama gerekli."]


# Geçersiz notlarda hata verilmesini kontrol eder.
@pytest.mark.parametrize("metin", ["", "   ", None, 123])
def test_gecersiz_not_ekle(metin):
    parsel = tahil_olustur()
    with pytest.raises(ValueError):
        parsel.not_ekle(metin)


# Not listesinin dışarıdan değiştirilmesini engeller.
def test_notlar_kapsulleme():
    parsel = tahil_olustur()
    parsel.not_ekle("Toprak kontrol edildi.")
    notlar = parsel.notlari_getir()
    notlar.clear()
    assert parsel.notlari_getir() == ["Toprak kontrol edildi."]


# Her parselin kendi not listesine sahip olduğunu kontrol eder.
def test_parsel_notlari_bagimsiz():
    p1 = tahil_olustur()
    p2 = sebze_olustur()
    p1.not_ekle("Sulama gerekli.")
    assert p2.notlari_getir() == []
# En yüksek beklenen verime sahip parseli kontrol eder.
def test_en_verimli_parsel():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    parsel = tahil_olustur()
    depo.ekle(parsel)
    assert servis.en_verimli_parsel() == parsel


# İki parselin verim farkını kontrol eder.
def test_verim_karsilastir():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    p1 = tahil_olustur()
    p2 = sebze_olustur()
    depo.ekle(p1)
    depo.ekle(p2)
    sonuc = servis.verim_karsilastir(p1.parsel_no, p2.parsel_no)
    assert sonuc["verim_farki"] == abs(
        p1.beklenen_verimi_hesapla() - p2.beklenen_verimi_hesapla()
    )


# Ekili alanın kullanım oranını kontrol eder.
def test_kullanim_orani():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    parsel = tahil_olustur()
    depo.ekle(parsel)
    servis.urun_ek(parsel.parsel_no, "Buğday")
    assert servis.kullanim_orani() == 100


# Toprak türüne göre verimi kontrol eder.
def test_toprak_turune_gore_verim():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    parsel = tahil_olustur()
    depo.ekle(parsel)
    assert servis.toprak_turune_gore_verim() == {
        parsel.toprak_turu: parsel.beklenen_verimi_hesapla()
    }


# Genel istatistik raporunu kontrol eder.
def test_istatistik_raporu():
    depo = ParselDeposu()
    servis = ParselServisi(depo)
    depo.ekle(tahil_olustur())
    rapor = servis.istatistik_raporu()
    assert rapor["toplam_parsel"] == 1
    assert rapor["bos_parsel"] == 1