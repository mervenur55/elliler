import pytest
from app.modules.module_1.base import TemelParsel
from app.modules.module_1.implementations import TahilParseli,SebzeParseli,MeyveBahcesi,ParselServisi
from app.modules.module_1.repository import ParselDeposu
def tahil_olustur():
    return TahilParseli("P001", "Kuzey Tarlası", 10, "Killi", "Buğday", 300)
def sebze_olustur():
    return SebzeParseli("P002", "Sebze Tarlası", 8, "Tınlı", 3, 500)
def meyve_olustur():
    return MeyveBahcesi("P003", "Elma Bahçesi", 6, "Kumlu", 40, 25)

def test_parsel_olusturma():
    parsel = tahil_olustur()
    assert parsel.parsel_no == "P001"
    assert parsel.alan_dekar == 10
    assert parsel.durum == "empty"
    assert parsel.urun_adi is None
def test_gecersiz_alan():
    for hatali_alan in (0, -5, "12", None, True, float("inf"), float("nan")):
        with pytest.raises(ValueError):
            TahilParseli("P001", "Test", hatali_alan, "Killi", "Buğday", 300)
def test_soyut_sinif_olusturulamaz():
    with pytest.raises(TypeError):
        TemelParsel("P001", "Test", 10, "Killi")
def test_beklenen_verim_hesabi():
    assert tahil_olustur().beklenen_verimi_hesapla() == 3000
    assert sebze_olustur().beklenen_verimi_hesapla() == 4000
    assert meyve_olustur().beklenen_verimi_hesapla() == 1000
def test_ozetle_her_tur_icin_farkli():
    assert tahil_olustur().ozetle() == "P001 | Kuzey Tarlası | 10 dekar | Boş"
    assert sebze_olustur().ozetle() == "P002 | Sebze Tarlası | 8 dekar | Boş | 3 günde bir sulanır"
    assert meyve_olustur().ozetle() == "P003 | Elma Bahçesi | 6 dekar | Boş | 40 ağaç"
def test_cok_bicimlilik():
    parseller = [tahil_olustur(), sebze_olustur(), meyve_olustur()]
    assert len({parsel.ozetle() for parsel in parseller}) == 3
    assert [parsel.beklenen_verimi_hesapla() for parsel in parseller] == [3000, 4000, 1000]
def test_gecersiz_sebze_degerleri():
    with pytest.raises(ValueError):
        SebzeParseli("P002", "Test", 8, "Tınlı", 0, 500)
    with pytest.raises(ValueError):
        SebzeParseli("P002", "Test", 8, "Tınlı", 2.5, 500)
    with pytest.raises(ValueError):
        SebzeParseli("P002", "Test", 8, "Tınlı", 3, -1)
def test_gecersiz_meyve_degerleri():
    with pytest.raises(ValueError):
        MeyveBahcesi("P003", "Test", 6, "Kumlu", 0, 25)
    with pytest.raises(ValueError):
        MeyveBahcesi("P003", "Test", 6, "Kumlu", 10.5, 25)
    with pytest.raises(ValueError):
        MeyveBahcesi("P003", "Test", 6, "Kumlu", 40, float("nan"))
def test_urun_ek_durumu_degistirir():
    parsel = tahil_olustur()
    parsel.urun_ek("Buğday")
    assert parsel.urun_adi == "Buğday"
    assert parsel.durum == "ekili"
def test_dolu_parsele_urun_ekilemez():
    parsel = tahil_olustur()
    parsel.urun_ek("Buğday")
    with pytest.raises(ValueError):
        parsel.urun_ek("Arpa")
def test_bos_parsel_adi_reddedilir():
    with pytest.raises(ValueError, match="Parsel adı"):
        TahilParseli("P001", "   ", 12, "Killi", "Buğday", 400)
def test_bos_urun_adi_durumu_degistirmez():
    parsel = tahil_olustur()
    with pytest.raises(ValueError, match="Ürün adı"):
        parsel.urun_ek("   ")
    assert parsel.urun_adi is None
    assert parsel.durum == "empty"
def test_gecersiz_durum_reddedilir():
    parsel = tahil_olustur()
    with pytest.raises(ValueError, match="Geçersiz durum"):
        parsel.durum = "abc"
    assert parsel.durum == "empty"
def test_bos_parsel_olustur_alt_sinifi_olusturur():
    parsel = TahilParseli.bos_parsel_olustur("P001", "Kuzey Tarlası", 12, "Killi", tahil_turu="Buğday", dekar_basina_verim_kg=400)
    assert isinstance(parsel, TahilParseli)
    assert parsel.durum == "empty"
def test_sozlukten_parsel_olusturma():
    veriler = {"parsel_no": "P002", "ad": "Sebze Tarlası", "alan_dekar": 8, "toprak_turu": "Tınlı", "sulama_araligi_gun": 3, "dekar_basina_verim_kg": 600}
    parsel = SebzeParseli.sozlukten_parsel_olustur(veriler)
    assert isinstance(parsel, SebzeParseli)
    assert parsel.sulama_araligi_gun == 3
    assert parsel.beklenen_verimi_hesapla() == 4800
def test_sozlukten_parsel_olustur_eksik_bilgi_reddedilir():
    with pytest.raises(ValueError):
        SebzeParseli.sozlukten_parsel_olustur({"parsel_no": "P002", "ad": "Sebze Tarlası"})
def test_alan_dogrulama_ve_donusum():
    assert TemelParsel.alan_gecerli_mi(12)
    assert not TemelParsel.alan_gecerli_mi(0)
    assert not TemelParsel.alan_gecerli_mi(-5)
    assert TemelParsel.dekari_metrekareye_cevir(12) == 12000
    with pytest.raises(ValueError):
        TemelParsel.dekari_metrekareye_cevir(-1)
def test_depo_parsel_ekler_ve_bulur():
    depo=ParselDeposu()
    parsel=tahil_olustur()
    depo.ekle(parsel)
    assert depo.numaraya_gore_bul("P001") is parsel
    assert depo.tumunu_getir() == [parsel]
def test_depo_parseli_siler():
    depo=ParselDeposu()
    depo.ekle(tahil_olustur())
    depo.sil("P001")
    assert depo.tumunu_getir()==[]
    with pytest.raises(ValueError,match="Parsel bulunamadı"):
        depo.numaraya_gore_bul("P001")
def test_depo_durumuna_gore_filtreler():
    depo=ParselDeposu()
    tahil=tahil_olustur()
    sebze=sebze_olustur()
    depo.ekle(tahil)
    depo.ekle(sebze)
    tahil.urun_ek("Buğday")
    assert depo.duruma_gore_filtrele("ekili")==[tahil]
    assert depo.duruma_gore_filtrele("empty")==[sebze]
def test_depo_parsel_olmayan_nesneyi_reddeder():
    depo=ParselDeposu()
    with pytest.raises(ValueError,match="Yalnızca parsel"):
        depo.ekle("P001")
def test_servis_parsel_ekler_ve_getirir():
    servis=ParselServisi(ParselDeposu())
    parsel=tahil_olustur()
    servis.parsel_ekle(parsel)
    assert servis.parsel_getir("P001") is parsel
def test_servis_durumu_sirasiyla_gunceller():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")
    assert parsel.durum == "ekili"

    servis.durum_guncelle("P001","buyuyor")
    assert parsel.durum =="buyuyor"
    servis.durum_guncelle("P001","hasada_hazir")
    assert parsel.durum=="hasada_hazir"
def test_servis_bos_parselin_asama_atlamasini_reddeder():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)

    with pytest.raises(ValueError,match="Geçersiz durum geçişi"):
        servis.durum_guncelle("P001","hasada_hazir")
    assert parsel.durum=="empty"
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
def test_servis_urune_gore_parselleri_listeler():
    servis=ParselServisi(ParselDeposu())
    tahil=tahil_olustur()
    servis.parsel_ekle(tahil)
    servis.parsel_ekle(sebze_olustur())
    servis.urun_ek("P001","Buğday")
    assert servis.urune_gore_listele("Buğday") == [tahil]
    assert servis.urune_gore_listele("Arpa") == []
def test_servis_toplam_ekili_alani_hesaplar():
    servis = ParselServisi(ParselDeposu())
    servis.parsel_ekle(tahil_olustur())
    servis.parsel_ekle(sebze_olustur())
    assert servis.toplam_ekili_alan() == 0

    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.urun_ek("P002", "Domates")

    assert servis.toplam_ekili_alan() == 18
def test_servis_bosaltilan_parsel_ekili_alana_girmez():
    servis = ParselServisi(ParselDeposu())
    servis.parsel_ekle(tahil_olustur())
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")
    assert servis.toplam_ekili_alan() == 10

    servis.parseli_bosalt("P001")

    assert servis.toplam_ekili_alan() == 0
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
def test_hasat_kaydi_olusturulunca_parsel_bosalir():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")

    def hasat_kaydet(parsel_no, urun_adi):
        return {"parsel_no": parsel_no, "urun_adi": urun_adi}

    kayit = servis.hasadi_tamamla("P001", hasat_kaydet)

    assert kayit == {"parsel_no": "P001", "urun_adi": "Buğday"}
    assert parsel.durum == "empty"
    assert parsel.urun_adi is None


def test_hasat_kaydi_basarisizsa_parsel_bosalmaz():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")
    servis.durum_guncelle("P001", "buyuyor")
    servis.durum_guncelle("P001", "hasada_hazir")

    def hasat_kaydet(parsel_no, urun_adi):
        raise ValueError("Hasat kaydı oluşturulamadı.")

    with pytest.raises(ValueError, match="Hasat kaydı oluşturulamadı"):
        servis.hasadi_tamamla("P001", hasat_kaydet)

    assert parsel.durum == "hasada_hazir"
    assert parsel.urun_adi == "Buğday"


def test_hazir_olmayan_parsel_icin_hasat_kaydi_cagrilmaz():
    servis = ParselServisi(ParselDeposu())
    parsel = tahil_olustur()
    servis.parsel_ekle(parsel)
    servis.urun_ek("P001", "Buğday")

    def hasat_kaydet(parsel_no, urun_adi):
        pytest.fail("Hasada hazır olmayan parsel için kayıt çağrıldı.")

    with pytest.raises(ValueError, match="Yalnızca hasada hazır"):
        servis.hasadi_tamamla("P001", hasat_kaydet)

    assert parsel.durum == "ekili"
    assert parsel.urun_adi == "Buğday"