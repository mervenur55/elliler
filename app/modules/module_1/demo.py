from .implementations import TahilParseli , SebzeParseli , MeyveBahcesi
parseller=[
    TahilParseli("P001", "Kuzey Tarlası", 12, "Killi", "Buğday", 400),
    SebzeParseli("P002", "Sebze Tarlası", 8, "Tınlı", 3, 600),
    MeyveBahcesi("P003", "Elma Bahçesi", 6, "Kumlu", 40, 25),
]
for parsel in parseller:
    print(parsel.ozetle())
    print("Beklenen verim:", parsel.beklenen_verimi_hesapla(), "kg")

