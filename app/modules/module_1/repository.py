from .base import TemelParsel

# Parselleri bellekte numaralarına göre saklayan depo sınıfı.
class ParselDeposu:

# Boş bir parsel sözlüğüyle depoyu başlatır.
    def __init__(self):
        self._parseller = {}

# Parsel numarasının boş olmayan bir metin olduğunu doğrular.
    @staticmethod
    def _numara_dogrula(parsel_no):
        if not isinstance(parsel_no, str) or not parsel_no.strip():
            raise ValueError("Parsel numarası boş olamaz.")

# Yeni parseli numarası daha önce kullanılmadıysa depoya ekler.
    def ekle(self, parsel):
        if not isinstance(parsel, TemelParsel):
            raise ValueError("Yalnızca parsel kaydı eklenebilir.")
        self._numara_dogrula(parsel.parsel_no)
        if parsel.parsel_no in self._parseller:
            raise ValueError(f"Bu parsel numarası zaten kayıtlı: {parsel.parsel_no}")
        self._parseller[parsel.parsel_no] = parsel

# Numarası verilen parseli bulur, yoksa hata verir.
    def numaraya_gore_bul(self, parsel_no):
        self._numara_dogrula(parsel_no)
        if parsel_no not in self._parseller:
            raise ValueError(f"Parsel bulunamadı: {parsel_no}")
        return self._parseller[parsel_no]

# Numarası verilen parseli depodan siler.
    def sil(self, parsel_no):
        self.numaraya_gore_bul(parsel_no)
        del self._parseller[parsel_no]

# Depodaki bütün parselleri liste olarak döndürür.
    def tumunu_getir(self):
        return list(self._parseller.values())

# Verilen durumdaki parselleri listeler.
    def duruma_gore_filtrele(self, durum):
        if durum not in TemelParsel.gecerli_durumlar:
            raise ValueError(f"Geçersiz durum: {durum}")
        return [parsel for parsel in self._parseller.values() if parsel.durum == durum]

# Verilen toprak türündeki parselleri listeler.
    def toprak_turune_gore_filtrele(self, toprak_turu):
        return [parsel for parsel in self._parseller.values() if parsel.toprak_turu == toprak_turu]

# Alanı verilen aralıkta olan parselleri listeler.
    def alan_araligina_gore_filtrele(self, en_az, en_cok):
        for sinir in (en_az, en_cok):
            if isinstance(sinir, bool) or not isinstance(sinir, (int, float)):
                raise ValueError("Alan sınırları sayı olmalıdır.")
            if not 0 <= sinir < float("inf"):
                raise ValueError("Alan sınırları sıfır veya pozitif ve sonlu olmalıdır.")

        if en_az > en_cok:
            raise ValueError("En az alan, en çok alandan büyük olamaz.")

        return [
            parsel
            for parsel in self._parseller.values()
            if en_az <= parsel.alan_dekar <= en_cok
        ]
# Depoda kaç parsel olduğunu verir.
    def sayi(self):
        return len(self._parseller)
#Numaraya ait kayıtlı parsel var mı diye bakar.
    def var_mi(self,parsel_no):
        self._numara_dogrula(parsel_no)
        return parsel_no in self._parseller
#Parsel numaralarını sıralar.
    def numaralari_getir(self):
        return sorted(self._parseller)
    
# Parselleri adlarında geçen kelimeye göre arar.
    def ada_gore_ara(self, parca):
        if not isinstance(parca, str) or not parca.strip():
            raise ValueError("Arama metni boş olamaz.")

        parca = parca.strip().casefold().replace("ı", "i").replace("\u0307", "")
        bulunanlar = []

        for parsel in self._parseller.values():
            ad = parsel.ad.casefold().replace("ı", "i").replace("\u0307", "")

            if parca in ad:
                bulunanlar.append(parsel)

        return bulunanlar
# Depodaki farklı toprak türlerini listeler.
    def toprak_turlerini_getir(self):
        turler = set()
        for parsel in self._parseller.values():
            turler.add(parsel.toprak_turu)
        return sorted(turler)