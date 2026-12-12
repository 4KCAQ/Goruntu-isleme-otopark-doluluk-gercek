# Proje Raporu: Masaüstü Otopark Doluluk Tespiti (Konu 08)

Bu rapor, **Digital Image Processing (Sayısal Görüntü İşleme)** dersi dönem projesi kapsamında geliştirilen klasik görüntü işleme tabanlı masaüstü otopark doluluk tespit sisteminin problem tanımını, yöntem mimarisini, veri ayrımını, deneysel sonuçlarını, hata analizini ve ekip üyelerinin katkılarını sunmaktadır.

> **Ders Kuralı Uyumu:** Sistemin hiçbir aşamasında derin öğrenme, hazır nesne tanıma modelleri, OCR veya öğrenilen sınıflandırıcılar (SVM, k-NN vb.) kullanılmamıştır. Tüm çıkarımlar renk uzayı dönüşümü, perspektif düzeltme, Canny kenar tespiti, morfolojik işlemler ve geliştirme verisi üzerinde belirlenen geometrik eşik kurallarına dayanmaktadır.

---

## 1. Problem Tanımı ve Hedefler

Sabit veya farklı açılardan çekilen masaüstü otopark şablonu (A4 kâğıt üzerine çizilmiş 3×2 düzende 6 park bölmesi: `p1`–`p6`) görüntülerinden her park yerinin **BOŞ (`0`)** veya **DOLU (`1`)** durumunu klasik görüntü işleme yöntemleriyle otomatik olarak belirlemek ve boş park yeri sayısını tahmin etmektir.

* **Temel Hedef:** Tekil görüntü işleme ölçütlerinin (Canny kenar yoğunluğu, HSV renk doygunluğu, CIELAB arka plan farkı) güçlü yönlerini birleştiren **çok kriterli hibrit doluluk tespiti modülünü (`src/detect_occupancy.py`)** geliştirmek ve tekil yaklaşımlarla karşılaştırmaktır.
* **İleri Hedef:** Düzensiz gölge (`golge`), park çizgisini taşan nesneler (`tasma`) ve eğik kamera açısı (`acili`) gibi zorlayıcı sahne koşullarında kararlı sonuç üretmektir.
* **Ölçüm Metrikleri:** Park yeri başına **Kesinlik **, **Duyarlılık **, **F1 Skoru**, **Bölme Doğruluğu**, **Tam Görüntü Doğruluğu** ve görüntü başına **Boş Yer Sayısı Ortalama Mutlak Hatası (MAE)**.

---

## 2. Veri Seti ve Adil Değerlendirme Düzeni (`data/`)

* **Şablon ve Nesneler:** Standart beyaz A4 kâğıda siyah kalemle çizilmiş 6 eş boyutlu park bölmesi; doluluk nesnesi olarak farklı renk, doku ve boyutlarda oyuncak arabalar kullanılmıştır. Boş zemin referansı olarak `data/dev/ref_bos.jpeg` alınmıştır.
* **Veri Ayrımı (~%70 Geliştirme / ~%30 Son Test):**
  * **`data/dev/` (42 görüntü / 252 park bölmesi — %70):** Normal aydınlatma ve üstten açı çekimleri (`img_01_normal.jpeg` – `img_42_normal.jpeg`). Tüm algoritma tasarımları, iç ilgi bölgesi kırpma payları ve karar eşikleri yalnızca bu küme üzerinde kalibre edilmiştir.
  * **`data/test/` (18 görüntü / 108 park bölmesi — %30):** Geliştirme sırasında görülmeyen yeni doluluk düzenleri ve zorlayıcı koşullar: gölgeli (`test_01_golge.jpeg`), çizgi taşmalı (`test_02_tasma.jpeg` – `test_13_tasma.jpeg`) ve eğik perspektifli (`test_14_acili.jpeg` – `test_18_acili.jpeg`) çekimler. Parametreler test kümesine göre kesinlikle değiştirilmemiştir.
* **Etiket Doğrulama (`data/labels.csv`):** Her görüntünün 6 bölmelik (`p1`..`p6`) gerçek etiketi `src/dogrula.py` aracı ile görsel olarak tek tek kontrol edilerek doğrulanmıştır.

---

## 3. Yöntem Mimarisi

Sistem 4 temel aşamadan oluşan klasik bir görüntü işleme hattı kullanır:

### 3.1. Referans Yüzey Tespiti ve Perspektif Düzeltme (`src/test_warp.py`)
Eğik açıyla çekilen fotoğraflarda beyaz A4 otopark şablonunu masa yüzeyinden ayırmak için görüntü BGR uzayından CIELAB renk uzayına dönüştürülür. Kontur ve çokgen yaklaşımı ile kağıdın 4 köşe noktası bulunur; `cv2.getPerspectiveTransform` ve `cv2.warpPerspective` uygulanarak görüntü sabit **600×900 piksel** kuşbakışı görünüme hizalanır.

### 3.2. Bölme Ayrıştırma (ROI Extraction)
Düzleştirilmiş **600×900** piksellik görüntü, 3 satır ve 2 sütundan oluşan 6 adet **300×300 piksel** park bölmesine (`p1`–`p6`) ayrılır. Dış masa çerçevesi ve bölme çizgisi sızıntılarını önlemek amacıyla kenarlardan güvenlik payı kırpılır.

### 3.3. Çok Kriterli Özellik Çıkarımı ve Hibrit Doluluk Kararı (`src/detect_occupancy.py` — Issue #2)
Tek bir görüntü işleme ölçütüne dayanmak; düşük kontrastlı nesnelerde kenar kaybına, beyaz/gri/siyah nesnelerde renk doygunluğu düşüklüğüne veya komşu araç gölgelerinde yanlış pozitif alarmlara yol açmaktadır. Bu sorunları gidermek için `src/detect_occupancy.py` modülünde dört tamamlayıcı klasik ölçütü birleştiren hibrit karar mimarisi geliştirilmiştir:

1. **Canny Kenar Yoğunluğu (`edge_r`):**
   * Gürültüyü bastırmak için uygulanan Gauss bulanıklaştırma sonrası Canny kenar çıkarımı ile nesne sınırları ve yüzey dokusundaki keskin geçiş yoğunluğu hesaplanır.
2. **HSV Renk Doygunluğu (`sat_r`):**
   * Beyaz/gri kağıt zemin üzerinde yer alan renkli veya belirgin ton farkına sahip nesneleri gölgelerden bağımsız olarak ayrıştırmak için HSV renk uzayındaki doygunluk ($S$) ve parlaklık ($V$) bileşenlerinden yararlanılır.
3. **CIELAB Arka Plan Farkı (`diff_r` — `data/dev/ref_bos.jpeg` Referanslı):**
   * Mevcut kare ile boş referans görüntüsü (`data/dev/ref_bos.jpeg`) CIELAB renk uzayına dönüştürülür.
   * CIELAB uzayı algısal parlaklığı ($L$) kromatik renk kanallarından ($a$: yeşil-kırmızı, $b$: mavi-sarı) ayırdığı için, yan park yerindeki bir nesnenin boş bölmeye düşürdüğü gölge yalnızca $L$ kanalını düşürürken kromatik $(a, b)$ farkını düşük tutar. Bu özellik gölge kaynaklı yanlış pozitiflerin bastırılmasını sağlar.
4. **İç İlgi Bölgesi Kontrolü (`inner_sat`, `inner_edge`):**
   * Park bölmesinin merkezine odaklanan daraltılmış iç ilgi bölgesi (inner ROI) üzerinde doygunluk ve kenar yoğunluğu ayrıca ölçülür. Bu sayede park çizgisine çok yakın duran nesneler ile çizgiyi aşarak komşu bölmeye taşan (`tasma`) nesnelerin ayırt edilmesi desteklenir.
5. **Birleşik Hibrit Karar Kuralı:**
   * Geliştirme verisi (`data/dev/`) üzerinde kalibre edilen eşik değerleri doğrultusunda `edge_r`, `sat_r`, `diff_r` ve `inner_sat` / `inner_edge` sinyalleri mantıksal karar kurallarıyla birleştirilerek her bölme için nihai **BOŞ (`0`)** veya **DOLU (`1`)** kararı üretilir.

### 3.4. Değerlendirme Kapsamında Karşılaştırılan Yaklaşımlar (`src/karsilastir.py`)
`src/detect_occupancy.py` modülündeki çok kriterli hibrit yaklaşımın başarımını doğrulamak amacıyla aynı veri seti üzerinde şu dört yaklaşım kıyaslanmıştır:
1. **Sadece Kenar (Canny):** Yalnızca kenar piksel yoğunluğu (`edge_r > 0.038`) ile karar.
2. **Sadece Renk (HSV):** Yalnızca doygunluk ve parlaklık maskesi (`sat_r`) ile karar.
3. **Sadece Arka Plan Farkı (LAB):** Yalnızca referans görüntü ile kromatik fark (`diff_r`) üzerinden karar.
4. **Hibrit Model (`src/detect_occupancy.py` — Önerilen):** Kenar, HSV doygunluk, CIELAB referans farkı ve inner ROI kontrollerini birleştiren çok kriterli karar modeli.

---

## 4. Deneysel Sonuçlar ve Karşılaştırma Tabloları

### 4.1. Geliştirme Kümesi Sonuçları (`data/dev/` — 42 Görüntü / 252 Park Bölmesi)

| Yöntem / Yaklaşım | Bölme Doğruluğu | Tam Görüntü | Kesinlik | Duyarlılık | F1 Skoru | Boş Yer MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| 1. Sadece Kenar (Canny, `0.038`) | %84.13 (212/252) | %26.19 (11/42) | 1.0000 | 0.6694 | 0.8020 | 0.952 |
| 2. Sadece Renk (HSV) | %100.00 (252/252) | %100.00 (42/42) | 1.0000 | 1.0000 | 1.0000 | 0.000 |
| 3. Sadece Arka Plan Farkı (LAB) | %88.10 (222/252) | %28.57 (12/42) | 1.0000 | 0.7521 | 0.8585 | 0.714 |
| **4. Hibrit Model (`detect_occupancy.py`)** | **%99.60 (251/252)** | **%97.62 (41/42)** | **0.9918** | **1.0000** | **0.9959** | **0.024** |

### 4.2. Son Test Kümesi Sonuçları (`data/test/` — 18 Görüntü / 108 Park Bölmesi)

| Yöntem / Yaklaşım | Bölme Doğruluğu | Tam Görüntü | Kesinlik | Duyarlılık | F1 Skoru | Boş Yer MAE |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| 1. Sadece Kenar (Canny, `0.038`) | %66.67 (72/108) | %0.00 (0/18) | 0.9744 | 0.5205 | 0.6786 | 1.889 |
| 2. Sadece Renk (HSV) | %92.59 (100/108) | %66.67 (12/18) | 0.9221 | 0.9726 | 0.9467 | 0.444 |
| 3. Sadece Arka Plan Farkı (LAB) | %81.48 (88/108) | %22.22 (4/18) | 0.9492 | 0.7671 | 0.8485 | 0.778 |
| **4. Hibrit Model (`detect_occupancy.py`)** | **%91.67 (99/108)** | **%72.22 (13/18)** | **0.9000** | **0.9863** | **0.9412** | **0.500** |

*Son test kümesinde tam görüntünün 6 bölmesinin tamamını eksiksiz doğru tahmin etme oranında (**Tam Görüntü Doğruluğu: %72.22 — 13/18 görüntü**) ve duyarlılıkta (**Recall: 0.9863**) Hibrit Model en yüksek başarımı göstermiştir.*

### 4.3. Genel Toplam ve Sahne Koşulu Bazlı Başarım (`dev` + `test` = 60 Görüntü / 360 Bölme)

| Yöntem / Yaklaşım | Genel Bölme Doğr. | Genel Tam Görüntü | Genel F1 | Genel MAE | `normal` F1 | `golge` F1 | `tasma` F1 | `acili` F1 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1. Sadece Kenar (Canny) | %78.89 (284/360) | %18.33 (11/60) | 0.7580 | 1.233 | 0.8020 | 0.9091 | 0.6761 | 0.6000 |
| 2. Sadece Renk (HSV) | %97.78 (352/360) | %90.00 (54/60) | 0.9796 | 0.133 | 1.0000 | 1.0000 | 0.9783 | 0.8696 |
| 3. Sadece Arka Plan Farkı (LAB) | %86.11 (310/360) | %26.67 (16/60) | 0.8547 | 0.733 | 0.8585 | 0.9091 | 0.8537 | 0.8205 |
| **4. Hibrit Model (`detect_occupancy.py`)** | **%97.22 (350/360)** | **%90.00 (54/60)** | **0.9747** | **0.167** | **0.9959** | **1.0000** | **0.9892** | **0.8333** |

* **Canny Eşik Duyarlılık Özeti (Genel):** `0.025` için F1 `0.9189` (MAE `0.333`), `0.038` için F1 `0.7580` (MAE `1.233`), `0.050` için F1 `0.5788` (MAE `1.917`), `0.065` için F1 `0.2202` (MAE `2.833`) ölçülmüştür.

---

## 5. Hata Analizi (Gölge, Taşma ve Eğik Perspektif)

1. **Gölge Koşulu (`golge` — F1: `1.0000`):**
   * Gerek `test_01_golge.jpeg` gerekse geliştirme kümesindeki gölgeli çekimlerde (`img_34_normal.jpeg`, `img_42_normal.jpeg`) komşu park yerlerine düşen koyu gölgeler yanlış pozitif üretmemiştir. CIELAB uzayında kromatik $(a, b)$ farkının (`diff_r`) ve HSV doygunluk (`sat_r`) ölçütünün birlikte kullanılması gölge etkisini başarıyla filtrelemiştir.
2. **Çizgi Taşması Koşulu (`tasma` — F1: `0.9892`):**
   * Hibrit model, çizgi taşması senaryosunda tüm tekil yöntemleri geride bırakarak **0.9892 F1** skoruna ulaşmıştır. İç ilgi bölgesi (`inner_sat`, `inner_edge`) kontrolleri sayesinde bölme sınırına yakın duran nesneler ile komşu bölmeye taşan nesneler yüksek doğrulukla ayrıştırılmıştır. Yalnızca tampon ucunun komşu bölmeye çok küçük oranda (~%1–2) girdiği sınır vakalarda güvenlik payı kırpımı nedeniyle nadir yanlış negatifler oluşmuştur.
3. **Eğik Perspektif Koşulu (`acili` — F1: `0.8333`):**
   * `test_14_acili.jpeg` – `test_17_acili.jpeg` gibi çok düşük kamera açısıyla çekilen görüntülerde ön sıradaki bölmelerde yer alan üç boyutlu nesnelerin üst gövdeleri bir arka sıradaki boş bölmelerin üzerine iz düşmektedir.
   * **Kök Neden (3B Paralaks):** `cv2.warpPerspective` yalnızca 2 boyutlu kâğıt düzlemini ortografik görünüme hizalar. Nesnelerin fiziksel yüksekliğinden kaynaklanan 3B perspektif taşması, tek kameralı 2B homografi dönüşümünün geometrik sınırlılığı olarak yanlış pozitiflere yol açmaktadır.

---

## 6. Ekip Üyeleri ve Katkı Dağılımı

| Ad Soyad | GitHub Kullanıcı Adı | Sorumlu Olduğu Bileşenler ve Katkılar |
| :--- | :--- | :--- |
| **Ersin Emre Akca** | `@4KCAQ` | Perspektif düzeltme ve ROI çıkarımı (`src/test_warp.py`), ara işlem görselleştirme (`src/pipeline_gorsel.py`), etiket doğrulama aracı (`src/dogrula.py`). |
| **Elif Cerit** | `@ceritelif` | Çok kriterli hibrit doluluk tespiti modülü (`src/detect_occupancy.py`: `ref_bos.jpeg` CIELAB arka plan farkı, Canny kenar yoğunluğu, HSV doygunluk ve inner ROI karar kuralları) ve deneysel sonuçların raporlanması (`Rapor.md`). |
| **Nisanur Çakallı** | `@nisanurcakalli98` | Yöntem karşılaştırma, F1/MAE ve Canny eşik analizi (`src/karsilastir.py`), literatür taraması (`Literatur.md`) ve proje kılavuzu (`README.md`). |