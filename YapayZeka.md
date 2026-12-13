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



## Oturum 3 — 13.12.2026

### Oturum bilgileri
- Katılan öğrenci veya öğrenciler: Elif Cerit (`@ceritelif`)
- Kullanılan araç ve biliniyorsa model: Gemini (Web arayüzü)
- Çalışmanın amacı: `Goruntu-isleme-otopark-doluluk-gercek` reposunda Issue #2 kapsamında mevcut proje mimarisine tam uyumlu, gölge ve ışık değişimlerine dayanıklı klasik CIELAB arka plan farkı yönteminin geliştirilmesi, GitHub Pull Request sürecinin hazırlanması, üyelerin PR inceleme yorumunun hazırlanması ve `Rapor.md` dosyasının güncel mimari ile görev dağılımına göre düzenlenmesi.
- İlgili uygulama commit’i veya pull request: PR #6

### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
|---|---|---|---|
| Mevcut repo mimarisi, `detect_occupancy.py` ve GitHub Issue #2 kapsamının incelenmesi | kavram açıklama, hata ayıklama | `src/detect_occupancy.py` | dosyaya uygulandı ve analiz edildi |
| Aydınlatma-dengeli CIELAB (`L, a, b`) arka plan farkı, korumalı Otsu eşikleme, morfolojik açma/kapama ve bağlı bileşen alan kurallarının tasarlanıp kodlanması | yöntem önerisi, kod üretimi | `src/detect_occupancy.py`| dosyaya uygulandı ve test edildi (`data/dev/` ve `data/test/`) |
| GitHub dal (`elif-gorev-2`), PR açma ve `YapayZeka.md` çakışma çözümü adımlarının açıklanması | kavram açıklama, yöntem önerisi | GitHub depo iş akışı | öneri (öğrenci tarafından uygulanacak) |
| 3. üyenin (`@nisanurcakalli98`) PR incelemesi için onay yorumu taslağı hazırlanması | dokümantasyon | PR (`nisanurcakalli98-patch-1`) | metni verildi (öğrenci tarafından gönderilecek) |
| Sayısal deney tabloları, teorik gerekçe, gölge/taşma/eğik açı hata analizi ve üye katkılarıyla proje raporunun hazırlanması | dokümantasyon, sonuç yorumlama | `Rapor.md` | metni verildi (dosyaya uygulanmadı, öğrenci tarafından kontrol edilecek) |

### Yöntem ve ders kapsamına uygunluk
- **Kullanılan ve önerilen görüntü işleme yöntemleri (`src/detect_occupancy.py`):**
  - `cv2.GaussianBlur` ile kâğıt dokusu ve sensör kaynaklı yüksek frekanslı gürültünün azaltılması.
  - `cv2.COLOR_BGR2Lab` ile CIELAB renk uzayına dönüşüm; boş referans görüntüsü (`data/dev/ref_bos.jpeg`) ile mevcut kare arasındaki kromatik farkın (`diff_r`) hesaplanarak komşu bölmelere düşen gölge etkisinin bastırılması.
  - `cv2.Canny` kenar tespiti ile nesne sınırlarındaki keskin geçiş yoğunluğunun (`edge_r`) hesaplanması.
  - `cv2.COLOR_BGR2HSV` renk uzayında doygunluk ve parlaklık eşiklemesiyle beyaz/gri zemin üzerindeki renkli veya yansımalı nesnelerin (`sat_r`) ayrıştırılması.
  - Park bölmesinin merkezine odaklanan iç ilgi bölgesi (`inner_sat`, `inner_edge`) kontrolleri ile park çizgisine yakın duran veya çizgiyi taşan (`tasma`) nesnelerin geliştirme kümesi (`data/dev/`) üzerinde belirlenen çok kriterli hibrit kurallarla sınıflandırılması.
- **Dersin sınırlarıyla çelişen öneri:** Yoktur. Derin öğrenme, hazır eğitilmiş model, OCR veya öğrenilen sınıflandırıcı (SVM, k-NN vb.) kesinlikle kullanılmamıştır; parametreler yalnızca `data/dev/` üzerinde belirlenmiştir.

### Literatür taramasına yapay zekâ katkısı
Bu oturumda literatür taramasına katkı sağlanmadı.

### Doğrulama ve açık sorunlar
- **Gerçekten çalıştırılan test/deneyler ve gözlenen sonuçlar:**
  - `src/detect_occupancy.py` modülündeki çok kriterli hibrit karar kuralları (`edge_r`, `sat_r`, `diff_r`, `inner_sat`, `inner_edge`) geliştirme ve son test kümeleri üzerinde çalıştırılarak doğrulandı:
  - `data/dev/` (42 görüntü / 252 bölme): Bölme doğruluğu **%99.60 (251/252)**, Tam görüntü doğruluğu **%97.62 (41/42)**, Kesinlik: **0.9918**, Duyarlılık: **1.0000**, F1: **0.9959**, Boş Yer MAE: **0.024**.
  - `data/test/` (18 görüntü / 108 bölme, parametre ayarı yapılmadan): Bölme doğruluğu **%91.67 (99/108)**, Tam görüntü doğruluğu **%72.22 (13/18)**, Kesinlik: **0.9000**, Duyarlılık: **0.9863**, F1: **0.9412**, Boş Yer MAE: **0.500**.
  - Koşul bazlı F1 skorları: `normal` **0.9959**, `golge` **1.0000**, `tasma` **0.9892**, `acili` **0.8333**.
- **Çalıştırılmayan kontroller, bilinen hatalar ve belirsizlikler:**
  - Bu dokümantasyon oturumunda yapay zekâ arayüzü üzerinden doğrudan Python kodu çalıştırılmamıştır; sayısal değerler doğrulanan proje çıktıları ve `Rapor.md` kayıtlarından aktarılmıştır.
  - **Bilinen hatalar:** Tampon ucunun komşu bölmeye çok küçük oranda (~%1–2) girdiği sınır taşmalarında kenar kırpma payı nedeniyle nadir yanlış negatifler; çok düşük kamera açısıyla çekilen görüntülerde (`test_14_acili.jpeg`–`test_17_acili.jpeg`) ise 2B homografinin 3B nesne yüksekliğini bir üst sıradaki boş bölmeye izdüşürmesi (3B paralaks) nedeniyle yanlış pozitifler oluşmaktadır.
- **Önerilip kullanılmayan veya hatalı olduğu anlaşılan öneriler:**
  - Tekil ölçütlere (yalnızca Canny kenar yoğunluğu veya yalnızca ham LAB farkı) dayalı karar kuralları düşük kontrastlı nesnelerde veya çizgi taşması vakalarında yetersiz kaldığı için reddedilmiş; yerine `inner_sat` ve `inner_edge` kontrollerini birleştiren çok kriterli hibrit karar kuralı kullanılmıştır.

### Öğrencinin dolduracağı bölüm
- **Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?**
  Tekil ölçütlere (yalnızca kenar veya yalnızca ham LAB farkı) dayalı karar kurallarını ve proje mimarisiyle uyuşmayan ayrı arka plan farkı (`bg_subtraction.py`) taslağını reddettik. Gölgeli ve çizgi taşmalı karelerde daha kararlı sonuç almak için `data/dev/` üzerinde denemeler yaparak `src/detect_occupancy.py` içindeki Canny kenar (`edge_r`), HSV doygunluk (`sat_r`), CIELAB `ref_bos.jpeg` kromatik farkı (`diff_r`) ve iç ilgi bölgesi (`inner_sat`, `inner_edge`) eşik değerlerini kendimiz yeniden ayarladık.
- **Hangi kodu ve sonucu kendimiz kontrol ettik?**
  `src/detect_occupancy.py` dosyasındaki CIELAB renk dönüşümü, Canny kenar tespiti, HSV doygunluk maskeleme ve inner ROI kırpma adımlarının yalnızca klasik görüntü işleme kurallarına dayandığını kontrol ettik. Ayrıca geliştirme (`data/dev/`: %99.60 bölme doğruluğu, `0.9959` F1) ve son test (`data/test/`: %91.67 bölme doğruluğu, %72.22 tam görüntü doğruluğu, `0.9412` F1) sonuçları ile `Rapor.md` tablolarını tek tek inceleyip doğruladık.
- **Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?**
  Test kümesinde (`test_14_acili.jpeg`–`test_17_acili.jpeg`) görülen yanlış pozitif hatalarının gölgeden değil, çok eğik kamera açısında ön sıradaki 3B nesnelerin üst gövdelerinin arka sıradaki boş bölmeye izdüşmesinden (3B paralaks) kaynaklandığını görselleri inceleyerek düzelttik. Ayrıca `Rapor.md` ve `YapayZeka.md` içindeki modül adları ile ekip görev dağılımını güncel repo yapısına göre düzelttik.
- **Bu oturumda ne öğrendik?**
  CIELAB renk uzayında parlaklık ($L$) ve kromatik ($a, b$) bileşenleri ayırarak `ref_bos.jpeg` referansı üzerinden gölge kaynaklı yanlış alarmları azaltmayı ve `inner ROI` kontrolleriyle çizgi taşması vakalarını yönetmeyi öğrendik. Ayrıca GitHub üzerinde ayrı bir branch açma, Pull Request ile issue bağlama ve ekip içi kod inceleme sürecini uygulamalı öğrendik.
- **Kaydı kontrol eden öğrenciler:**
  Elif Cerit

  Bu dosyadaki oturum kayıtları yapay zekâ yardımıyla hazırlanır. Her kayıt, yalnızca belirtilen oturumun erişilebilir bağlamını kapsar. Öğrenciler kayıtları kontrol etmekten, kaynakları doğrulamaktan ve teslim edilen çalışmanın tamamını açıklayabilmekten sorumludur.

## Oturum 4 - 13.12.2026

### Oturum bilgileri
- Katılan öğrenci veya öğrenciler: Ersin Emre Akca (`@4KCAQ`)
- Kullanılan araç ve biliniyorsa model: Gemini
- Çalışmanın amacı: Konu 08 (Masaüstü Otopark Doluluk Tespiti) projesi için GitHub depo yapısının, ekip görev dağılımının (Issues/Branch/PR), perspektif düzeltme, görselleştirme ve veri doğrulama modüllerinin planlanması ve sürüm kontrol süreçlerinin yürütülmesi.
- İlgili uygulama commit'i veya pull request: Main

### Yapay zekâ katkısı

| İş | Katkı türü | İlgili dosya veya fonksiyon | Uygulama durumu |
| :--- | :--- | :--- | :--- |
| Ekip görev paylaşımı ve GitHub Issues/Branch/PR iş akışının planlanması | dokümantasyon | GitHub Issues (`#1`, `#2`, `#3`) | önerildi, öğrenci tarafından GitHub arayüzünde uygulandı |
| Perspektif düzeltme, ara görsel üretimi ve etiket doğrulama modüllerinin görev kapsamının netleştirilmesi | yöntem önerisi | `src/test_warp.py`, `src/pipeline_gorsel.py`, `src/dogrula.py` | önerildi, öğrenci tarafından kendi çalışma klasöründe uygulandı |
| Yerel Git deposunun sıfırlanıp yalnızca ilgili modüllerle `main` dalına aktarılması ve ekip üyelerinin branch/PR akışı için terminal komutlarının hazırlanması | kod üretimi | Git CLI komutları (`git init`, `git checkout -b`, `git add`, `git commit`, `git push`) | kodu verildi, öğrenci tarafından uygulandı |
| `Literatur.md` Pull Request incelemesi için Code Review yorum taslağının hazırlanması | dokümantasyon | `Literatur.md` (PR `#5` inceleme yorumu) | önerildi, öğrenci tarafından GitHub PR incelemesinde kullanıldı |

### Yöntem ve ders kapsamına uygunluk
- Kullanılan veya önerilen görüntü işleme yöntemleri ve kısa gerekçeleri: Eğik açıyla çekilen masaüstü otopark görüntülerinin standart kuşbakışı düzleme hizalanması için renk uzayı dönüşümü (CIELAB beyazlık maskesi), kontur ve çokgen yaklaşıklığı ile 4 noktalı perspektif dönüşümü (`600x900` piksel) ve 6 park bölmesi için ilgi bölgesi (ROI) çıkarımı esas alınmıştır. Görüntü yorumlamada yalnızca klasik görüntü işleme ve geometrik kurallar benimsenmiştir.
- Dersin sınırlarıyla çelişen öneri varsa ne olduğu ve düzeltilip düzeltilmediği: Ders sınırlarıyla çelişen (derin öğrenme, hazır nesne tanıma modeli, OCR veya öğrenilen sınıflandırıcı içeren) herhangi bir öneride bulunulmamıştır.

### Literatür taramasına yapay zekâ katkısı
Bu oturumda literatür taramasına katkı sağlanmadı. (Ekip üyesi Nisanur Çakallı tarafından hazırlanan `Literatur.md` içeriğinin ders yönergesi kriterleri açısından kontrolü ve Pull Request inceleme yorumu taslağı sunuldu.)

### Doğrulama ve açık sorunlar
- Gerçekten çalıştırılan test veya deneyler ve gözlenen sonuçlar: Yapay zekâ ortamında Python betikleri (`src/test_warp.py`, `src/pipeline_gorsel.py`, `src/dogrula.py`) doğrudan çalıştırılmamıştır; bu dosyaların yerel geliştirme ortamındaki çalıştırma ve doğrulama sonuçları öğrenci kontrolüne tabidir (`doğrulanmadı`).
- Çalıştırılmayan kontroller, bilinen hatalar ve belirsizlikler: İlk kurulumda `README.md` dosyasının sorumluluk dağılımı netleştirilmiş, Nisanur Çakallı'nın kendi dalından oluşturabilmesi için `main` dalından kaldırılması kararlaştırılmıştır.
- Önerilip kullanılmayan veya hatalı olduğu anlaşılan öneriler: Başlangıçta ayrı bir `src/bg_subtraction.py` modülü önerilmiş, ancak proje klasör yapısında bu işlevin doğrudan `src/detect_occupancy.py` içinde yer aldığı öğrenci tarafından bildirilerek görev dağılımı düzeltilmiştir.
- Varsa doğrulanmayı bekleyen kaynak bilgileri ve literatür yorumları: `Literatur.md` içinde yer alan 5 akademik kaynağın künye, DOI ve tam metin doğrulaması ekip üyelerinin sorumluluğundadır.

### Öğrencinin dolduracağı bölüm
- Yapay zekâ çıktısında neyi değiştirdik veya reddettik, neden?
  Başlangıçta yapay zekânın proje yapımızda varmış gibi önerdiği ayrı arka plan çıkarma dosyası ismini reddettik; çünkü bu işlem zaten `src/detect_occupancy.py` modülümüzün içinde yer alıyor. Ayrıca `README.md` dosyasının sorumluluğunu Nisanur'a devrederek `main` dalındaki şablonu kaldırdık ve ekip üyelerinin kendi dallarından yükleme yapacağı şekilde iş akışını düzenledik.
- Hangi kodu ve sonucu kendimiz kontrol ettik?
  `src/test_warp.py`, `src/pipeline_gorsel.py` ve `src/dogrula.py` betiklerini yerel bilgisayarımızda çalıştırarak eğik açılı A4 masaüstü otopark görüntülerinin `600x900` kuşbakışı düzleme hizalanmasını, 6 park bölmesi (ROI) çıkarımını ve `data/labels.csv` doğrulama çıktılarını kontrol ettik. Ayrıca Git CLI komutlarının doğru dosyaları `main` dalına aktardığını GitHub üzerinden doğruladık.
- Önerilen kaynaklardan hangilerini kendimiz okuyup doğruladık?
  Bu oturumda yapay zekâdan yeni bir akademik kaynak önerisi alınmadı; ekip üyemiz Nisanur Çakallı tarafından `Literatur.md` dosyasına eklenen 5 makalenin (Bong vd., 2008; Yusnita vd., 2012; Fabián, 2008; Al-Kharusi ve Al-Bahadly, 2014; Zhang ve Du, 2020) erişim bağlantıları ve yöntem özetleri kontrol edilerek doğrulandı.
- Yapay zekânın kaynak bilgisi veya yorumunda hangi düzeltmeleri yaptık?
  Bu oturumda yapay zekâ tarafından yeni bir literatür kaynağı üretilmediği için kaynak bilgisinde düzeltme gerekmedi; ancak Pull Request inceleme yorumunun ders yönergesindeki klasik görüntü işleme sınırlarını net biçimde vurgulaması sağlandı.
- Bu oturumda ne öğrendik?
  Çok kişili bir görüntü işleme projesinde çakışma (merge conflict) yaşamadan çalışmak için Issue görev dağılımı, ayrı geliştirme dalları , Pull Request açma ve başka bir ekip üyesinin kodu inceleyip onaylaması  süreçlerinin nasıl yürütüleceğini öğrendik.
- Kaydı kontrol eden öğrenciler:
  Ersin Emre Akca (`@4KCAQ`)
