import pytest
from app.modules.module_1.implementations import TahilParseli
def test_create_field():
    parsel=TahilParseli("P001", "Kuzey Tarlası", 12, "Killi", "Buğday", 400)
    assert parsel.durum=="empty"
    assert parsel.urun_adi is None
    assert parsel.beklenen_verimi_hesapla()==4800

@pytest.mark.parametrize("alan",[0,-5])
def test_invalid_area_raises_error(alan):
    with pytest.raises(ValueError):
        TahilParseli("P002", "Güney Tarlası", alan, "Killi", "Arpa", 350)