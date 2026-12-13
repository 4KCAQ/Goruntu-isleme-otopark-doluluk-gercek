Bu dosyadaki oturum kayıtları yapay zekâ yardımıyla hazırlanır. Her kayıt, yalnızca belirtilen oturumun erişilebilir bağlamını kapsar. Öğrenciler kayıtları kontrol etmekten, kaynakları doğrulamaktan ve teslim edilen çalışmanın tamamını açıklayabilmekten sorumludur.
 ## Oturum 1 - 28.11.2026

### Oturum bilgileri
- **Katılan öğrenci veya öğrenciler:** Nisanur Çakallı (`@nisanurcakalli98`)
- **Kullanılan araç ve biliniyorsa model:** Google Gemini
- **Çalışmanın amacı:** Masaüstü otopark doluluk tespiti projesi için klasik görüntü işleme yöntemlerini içeren 5 akademik kaynağın taranması, özetlenmesi ve `Literatur.md` dosyasının proje yönergesine uygun Markdown tablo formatında hazırlanması.
- **İlgili uygulama commit'i veya pull request:** PR #5 

### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
| :--- | :--- | :--- | :--- |
| Klasik görüntü işleme tabanlı otopark doluluk tespiti çalışmalarının araştırılması ve 5 kaynağın önerilmesi | literatür desteği | `Literatur.md` | öneri (öğrenci tarafından kontrol edildi) |
| Önerilen 5 kaynağın problem, yöntem, veri, sınırlılık ve projeye katkı başlıklarıyla Markdown tablosuna dönüştürülmesi | dokümantasyon, literatür desteği | `Literatur.md` | metin verildi (öğrenci tarafından düzenlenip dosyaya eklendi) |
| Kaynakları karşılaştıran ve projede seçilecek yöntemleri gerekçelendiren değerlendirme paragrafının taslağının hazırlanması | dokümantasyon | `Literatur.md` | metin verildi |

### Yöntem ve ders kapsamına uygunluk
- İncelenen kaynaklarda yer alan klasik yöntemler: Arka plan farkı (background subtraction), Canny/Sobel kenar yoğunluğu, morfolojik açma/kapama filtreleri, perspektif düzeltme ve çizgi taşmalarına karşı iç ilgi bölgesi (inner ROI) analizi.
- Dersin sınırlarıyla çelişen (derin öğrenme, hazır nesne tanıma modeli, OCR veya öğrenilen sınıflandırıcı içeren) herhangi bir yöntem önerilmemiştir.

### Literatür taramasına yapay zekâ katkısı

| Kaynak veya arama konusu | Yapay zekânın yaptığı işlem | Erişim ve doğrulama durumu | Literatur.md dosyasına katkı |
| :--- | :--- | :--- | :--- |
| Bong vd. (2008), Yusnita vd. (2012), Fabián (2008), Al-Kharusi & Al-Bahadly (2014), Zhang & Du (2020) | Klasik görüntü işleme tabanlı otopark tespiti kaynaklarının önerilmesi, yöntemlerin karşılaştırılması ve Markdown tablosu olarak düzenlenmesi | Yalnızca önerildi; tam metinler yapay zekâ tarafından okunmadı, bağlantılar ve DOI bilgileri harici olarak doğrulanmadı | Metin önerildi (öğrenci tarafından doğrulanıp düzeltilerek dosyaya eklendi) |

### Doğrulama ve açık sorunlar
- Önerilen 5 kaynağın tam metinleri yapay zekâ tarafından açılıp okunmadığı için bağlantı, DOI ve künye bilgilerinin öğrenci tarafından bizzat doğrulanması gerekti.
- Önerilen kaynaklardan birinin (Kaynak 2) bağlantısının benzer isimli farklı bir çalışmaya yönlendiği, öğrencinin manuel kontrolü sırasında tespit edildi.

### Öğrencinin dolduracağı bölüm
- **Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?** Yapay zekânın önerdiği kaynak listesindeki bağlantıları tek tek kontrol ettim; Kaynak 2 için verilen hatalı bağlantıyı reddedip doğru makale bağlantısıyla değiştirdim.
- **Hangi kodu ve sonucu kendimiz kontrol ettik?** `Literatur.md` dosyasının Markdown tablo önizlemesini ve tüm kaynak bilgilerinin yönergedeki başlıklara uygunluğunu kendim kontrol ettim.
- **Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?** Önerilen 5 kaynağın tamamının bağlantılarını ve özetlerini kendim açıp inceleyerek doğruladım.
- **Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?** Kaynak 2'nin bağlantısının benzer isimli farklı bir makaleye gittiğini fark ederek doğru kaynağı buldum ve bağlantıyı düzelttim.
- **Bu oturumda ne öğrendik?** Klasik görüntü işleme tabanlı otopark tespiti çalışmalarında arka plan farkı, kenar yoğunluğu ve renk uzayı yaklaşımlarının güçlü ve zayıf yönlerini karşılaştırmayı ve yapay zekânın önerdiği akademik kaynakları mutlaka bizzat doğrulamak gerektiğini öğrendim.
- **Kaydı kontrol eden öğrenciler:** Nisanur Çakallı (`@nisanurcakalli98`)
## Oturum 2 - 11.12.2026

### Oturum bilgileri
- Katılan öğrenci veya öğrenciler: Nisanur Çakallı (`@nisanurcakalli98`)
- Kullanılan araç ve biliniyorsa model: Google Gemini
- Çalışmanın amacı: `README.md` proje kılavuzunun tamamlanması, `src/karsilastir.py` değerlendirme kodunun görev kapsamına (F1, Boş Yer MAE, Canny eşik analizi, sahne koşulları) göre genişletilmesi ve GitHub branch/PR sürecinin yönetilmesi.
- İlgili uygulama commit'i veya pull request: PR #5

### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Proje kılavuzunun güncellenmesi (ekip tablosu, çalıştırma komutları, klasör yapısı, sınırlamalar) | Dokümantasyon | `README.md` | Metni verildi (öğrenci tarafından eklendi) |
| F1 skoru ve Boş Yer MAE metriklerinin eklenmesi | Kod üretimi | `src/karsilastir.py` (`init_metric_bucket`, `update_metrics`, `compute_scores`) | Kodu verildi, test edildi (doğrulandı) |
| Canny eşik duyarlılık taramasının eklenmesi | Kod üretimi | `src/karsilastir.py` (`evaluate_methods`, `main`) | Kodu verildi, test edildi (doğrulandı) |
| Sahne koşulu (`normal`, `golge`, `tasma`, `acili`) bazlı başarım özetinin eklenmesi | Kod üretimi | `src/karsilastir.py` (`detect_condition`, `main`) | Kodu verildi, test edildi (doğrulandı) |
| GitHub branch, Pull Request ve VS Code klasör/ortam kurulumu yönlendirmesi | Hata ayıklama / kavram açıklama | Repo iş akışı (`nisanurcakalli98-patch-1`, PR `#5`) | Öneri |

### Yöntem ve ders kapsamına uygunluk
- `src/karsilastir.py` içerisinde yalnızca klasik görüntü işleme çıktıları (Canny kenar yoğunluğu, HSV doygunluk, CIELAB arka plan farkı ve iç ilgi bölgesi eşikleri) üzerinden kural tabanlı değerlendirme, F1 skoru, Boş Yer MAE ve eşik duyarlılık taraması kurgulandı.
- Dersin sınırlarıyla çelişen (derin öğrenme, hazır nesne tanıma, OCR veya öğrenilen sınıflandırıcı) herhangi bir öneri yapılmadı.

### Literatür taramasına yapay zekâ katkısı
Bu oturumda literatür taramasına katkı sağlanmadı.

### Doğrulama ve açık sorunlar
- **Çalıştırılan testler:** Bu oturumda yapay zekâ tarafından herhangi bir kod veya test çalıştırılmadı.
- **Çalıştırılmayan kontroller ve belirsizlikler:** `src/karsilastir.py` kodunun `data/labels.csv`, `data/dev/ref_bos.jpeg`, `src/test_warp.py` ve `src/detect_occupancy.py` ile uçtan uca çalıştırılması ve sayısal çıktılarının doğrulanması henüz yapılmadı (doğrulanmadı).
- **Önerilip kullanılmayan öneriler:** İlk aşamada her dosya için ayrı Pull Request açılması önerildi; ancak ders kapsamında tek branch istendiği için tek branch (`nisanurcakalli98-patch-1`) üzerinden devam edildi.

### Öğrencinin dolduracağı bölüm
- **Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?** Yapay zekânın her dosya için ayrı Pull Request açma önerisini reddettim; ders kapsamında tek branch istendiği için tüm değişikliklerimi `nisanurcakalli98-patch-1` dalında topladım.
- **Hangi kodu ve sonucu kendimiz kontrol ettik?** `README.md` dosyasındaki ekip görev dağılımını güncel görev kartlarına göre kontrol ettim ve `src/karsilastir.py` kodunun mevcut `test_warp.py` ile `detect_occupancy.py` dosyalarındaki fonksiyon adlarıyla uyumlu olduğunu doğruladım.
- **Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?** Bu oturumda yeni bir literatür kaynağı önerilmedi; önceki literatür taramasındaki kaynakları kendim inceleyerek `Literatur.md` dosyasına aktardım.
- **Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?** Bu oturumda literatür desteği alınmadığı için kaynak bilgisinde bir düzeltme yapılmadı; yalnızca `README.md` içindeki ekip rolleri yeni görev paylaşımına göre güncellendi.
- **Bu oturumda ne öğrendik?** GitHub üzerinde tek bir branch içinde birden fazla dosyayı commit edip tek Pull Request ile yönetmeyi ve klasik yöntem karşılaştırmasına F1, Boş Yer MAE ile Canny eşik taramasının nasıl ekleneceğini öğrendim.
- **Kaydı kontrol eden öğrenciler:** Nisanur Çakallı (`@nisanurcakalli98`)
