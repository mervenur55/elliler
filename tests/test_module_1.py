import pytest
from app.modules.module_1.implementations import TahilParseli,SebzeParseli,MeyveBahcesi
def test_create_field():
    parsel=TahilParseli("P001", "Kuzey Tarlası", 12, "Killi", "Buğday", 400)
    assert parsel.durum=="empty"
    assert parsel.urun_adi is None
    assert parsel.beklenen_verimi_hesapla()==4800

@pytest.mark.parametrize("alan",[0,-5])
def test_invalid_area_raises_error(alan):
    with pytest.raises(ValueError):
        TahilParseli("P002", "Güney Tarlası", alan, "Killi", "Arpa", 350)
def test_sebze_parseli_ozet_ve_verim():
    parsel = SebzeParseli("P002", "Sebze Tarlası", 8, "Tınlı", 3, 600)
    assert "3 günde bir sulanır" in parsel.ozetle()
    assert parsel.beklenen_verimi_hesapla()==4800
def test_meyve_bahcesi_ozet_ve_verim():
    parsel = MeyveBahcesi("P003", "Elma Bahçesi", 6, "Kumlu", 40, 25)
    assert "40 ağaç" in parsel.ozetle()
    assert parsel.beklenen_verimi_hesapla()==1000