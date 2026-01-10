# BLM101 - Bilgisayar Mühendisliğine Giriş Dönem Projesi

## 👤 Öğrenci Bilgileri
* **Adı Soyadı:** Ebubekir Doğan
* **Öğrenci No:** 25360859319
* **Bölüm:** Bilgisayar Mühendisliği

---

## 📚 Proje Konusu: Ağlar, İnternet ve Web Teknolojileri
Bu proje kapsamında; İnternet ve Web kavramlarının farkları, çalışma mimarileri (İstemci-Sunucu), protokoller (TCP/IP, HTTP) ve işaretleme dilleri (HTML/XML) teorik olarak incelenmiş, ardından Python kullanılarak bu bilgileri pekiştiren pratik bir uygulama geliştirilmiştir.

---

## 🎥 Proje Sunum Videosu
Projenin detaylı anlatımı, kodların incelenmesi ve çalışma testini içeren YouTube videosuna aşağıdaki linkten ulaşabilirsiniz:

👉 **https://youtu.be/05jwE99uj3w** 👈

---

## 💻 Python Projesi: Otomatik HTML Sayfa Üreteci

### 📝 Proje Açıklaması
Bu Python uygulaması, kullanıcıdan terminal üzerinden kişisel bilgilerini (isim, biyografi, dersler, hobiler) alarak, bu verileri işler ve şık tasarımlı, kişisel bir Web Sayfası (`index.html`) üretir.

### ⚙️ Algoritma Mantığı ve Kod Detayları
1.  **Veri Girişi (Input):** Kullanıcıdan `input()` fonksiyonu ile veriler alınır. Özellikle dersler ve hobiler virgül ile ayrılarak (Örn: Matematik, Fizik) istenir.
2.  **Veri İşleme (String Manipulation):** Girilen string veriler, Python'daki `.split(",")` metodu ile parçalanarak birer listeye dönüştürülür. Bu sayede veriler üzerinde döngü kurulabilir hale gelir.
3.  **HTML Şablonu ve F-Strings:** Python'ın `f-string` yapısı kullanılarak, dinamik bir HTML şablonu oluşturulur. HTML etiketleri arasına Python değişkenleri gömülür.
    * *Döngüler:* Dersler ve hobiler listesi `for` döngüsü ile gezilerek her biri için otomatik `<li>` etiketi oluşturulur.
4.  **Dosya İşlemleri (File I/O):**
    * `with open("index.html", "w", encoding="utf-8")` yapısı kullanılarak dosya güvenli bir şekilde oluşturulur.
    * `UTF-8` kodlaması sayesinde Türkçe karakter sorunları önlenir.
    * `Context Manager` (with yapısı) sayesinde işlem bitince dosya otomatik kapanır ve bellek yönetimi sağlanır.

### 🚀 Nasıl Çalıştırılır?
1.  Bilgisayarınızda Python'ın yüklü olduğundan emin olun.
2.  `kodlar` klasöründeki `.py` dosyasını bir terminalde çalıştırın.
3.  Sizden istenen bilgileri girin.
4.  Programın çalıştığı dizinde oluşan `index.html` dosyasını tarayıcınızda açın.
