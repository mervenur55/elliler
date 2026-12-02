from . implementations import TahilParseli
parsel=TahilParseli("P001","Kuzey Tarlası",12,"Killi","Buğday",400)
print(parsel.ozetle())
print("Beklenen verim:" ,parsel.beklenen_verimi_hesapla(),"kg")
