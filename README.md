# AKILLI TARIM YÖNETİM SİSTEMİ
Hitit Üniversitesi Bilgisayar Mühendisliği Bölümü Nesne Yönelimli Programlama Dersi Projesi

# PROJENİN AMACI
Bu poje, tarım arazilerinin, ekili ürünlerin, hasat kayıtlarının ve depo stoklarının yönetilmesi amacı ile Python kullanılarak geliştirilmiştir.

# EKİP VE GÖREV DAĞILIMI
Ekip numarası: 10
Ekip adı: Elliler
Merve Nur Erken- Modül 3: Hasat ve depo yönetimi
Melike Akkuş- Modül 1: Parsel yönetimi

## ÖĞRENCİLERİN YAZDIĞI DOSYALAR VE SINIFLAR

### Merve Nur Erken

Dosyalar:
- app/modules/module_3/base.py
- app/modules/module_3/implementations.py
- app/modules/module_3/repository.py
- app/modules/module_3/demo.py
- tests/test_module_3.py

Sınıflar:
- HasatTemel
- TahilHasadi
- SebzeHasadi
- MeyveHasadi
- HasatServisi
- HasatRepository

### Melike Akkuş

Dosyalar:
- app/modules/module_1/base.py
- app/modules/module_1/implementations.py
- app/modules/module_1/repository.py
- app/modules/module_1/demo.py
- tests/test_module_1.py

Sınıflar:
- TemelParsel
- TahilParseli
- SebzeParseli
- MeyveBahcesi
- SeraParseli
- ParselServisi
- ParselDeposu

### Ortak çalışmalar

- main.py: Modüller arası entegrasyon

# MODÜL 1 - PARSEL YÖNETİMİ
-parsel oluşturma,silme ve listleme
-parsele ürün ekme
-parsel durumlarını güncelleme
-toprak türüne göre filtreleme
-beklenen verim hesaplama
-parsel arama ve sıralama
-parsel istatistikleri ve roparlama
-hasada hazır parsellerin yönetimi

# MODÜL 3 - HASAT VE DEPO YÖNETİMİ
-Tahıl,sebze ve meyve hasat kayıtlarının oluşturulması
-hasat kayıtlarının eklenmesi, silinmesi ve güncellenmesi
-ürünlerin depolanması
-bozulan ve satılan ürünlerin takibi
-depo kapasitesi ve doluluk oranı hesaplama
-tahılların nem oranı ve kuru madde miktarının hesaplanması
-meyvelerin kalibre kontrolü
-sebzelerin raf ömrü ve bozulma riski kontrolü
-ürün,kalite ve parsel bazlı raporlama
-tarihe göre hasat kayıtlarının filtrelenmesi
-hasat arama,sıralama ve istatistik işlemleri
-parsel verimi ve kayıp oranı hesaplama

# KULLANILAN NESNE YÖNELİMLİ PROGRAMLAMA KAVRAMLARI
-Soyutlama
-kalıtım
-kapsülleme
-çok biçimlilik
-property ve setter
-sınıf metotları(classmethod)
-statik metotları(staticmethod)
-hata yönetimi

# MODÜLLER ARASI ENTEGRASYON
Parsel Yönetimi ve Hasat ve Depo Yönetimi modülleri main.py dosyasında birleştirilmiştir.
Parsel oluşturulduktan sonra ürün ekilir ve parsel hasada hazır duruma getirilir. Parselin beklenen hasat miktarı hesaplanır. Hasat işlemi gerçekleştirildiğinde Hasat modülünde ilgili ürünün kaydı oluşturulur ve parsel boş duruma geçirilir.

İki modül arasındaki parsel kimliği farklılığı sözlük kullanılarak giderilmiştir.

Hasat kaydı oluşturulduktan sonra ürün depoya alınır. Toplam depo stoğu, kaliteye göre ürün miktarı, depo kapasitesi, boş kapasite ve depo doluluk oranı hesaplanır.

Son olarak parselin gerçekleşen hasat verimi hesaplanarak kullanıcıya gösterilir.

Bu işlemler sayesinde iki modülün birlikte ve uyumlu çalışması sağlanmıştır.

# KULLANILAN TEKNOLİJİLER VE BAĞIMLILIKLAR
-python3
-abc: Soyut sınıflarının oluşturulması
-datetime: tarih işlemleri
-unittest: hasat ve depo yönetimi modülünün test işlemleri
-pytest: Parsel modülünün test işlemleri
-git ve github

abc, datetime ve unittest Python'un standart kütüphaneleridir. Ek kurulum gerektirmez. Ek bir kurulum gerekmemektedir.
pytest kütüphanesinin kurulması için terminalde aşağıdaki komut çalıştırılmadır
python -m pip install pytest

# PROJENİN ÇALIŞTIRILMASI
-ANA PROGRAM:
python main.py
-PARSEL MODÜLÜ DEMOSU:
python -m app.modules.module_1.demo
-HASAT VE DEPO MODÜLÜ DEMOSU:
python -m app.modules.module_3.demo

# TESTLERİN ÇALIŞTIRILMASI
-TÜM TESTLER
python -m pytest tests -v
-PARSEL MODÜLÜ TESTLERİ
python -m pytest tests/test_module_1.py -v
-HASAT VE DEPO MODÜLÜ TESTLERİ
python -m unittest discover -s tests -p 'test-module_3.py'-v

# TEST SONUÇLARI
Proje kapsamında gerçekleştirilen toplam 167 test başarıyla tamamlanmıştır.

Hasat ve Depo Yönetimi modülüne ait 64 testin tamamı başarılıdır. Modüller arası entegrasyon da ana program üzerinden çalıştırılarak doğrulanmıştır.