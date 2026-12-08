# Masaüstü Otopark Doluluk Tespiti (Klasik Görüntü İşleme)

Bu proje, **Digital Image Processing (Sayısal Görüntü İşleme)** dersi dönem projesi (Konu 08) kapsamında geliştirilmiştir. A4 kâğıt üzerine çizilmiş 6 bölmeli bir masaüstü otopark şablonundaki park yerlerinin, üzerlerine yerleştirilen nesneler (madeni para, silgi vb.) aracılığıyla **BOŞ (0)** veya **DOLU (1)** olarak klasik görüntü işleme yöntemleriyle tespit edilmesini amaçlar.

> **Ders Kuralı Uyumu:** Sistemde derin öğrenme, hazır nesne tanıma modelleri, OCR veya öğrenilen sınıflandırıcılar (SVM, k-NN vb.) **kullanılmamıştır**. Tüm çıkarımlar renk uzayı dönüşümü, perspektif düzeltme, kenar tespiti, morfolojik işlemler ve geometrik eşik kurallarına dayanmaktadır.

---

## Ekip Üyeleri

| Ad Soyad | GitHub Kullanıcı Adı | Sorumlu Olduğu Bileşenler |
| :--- | :--- | :--- |
| Ersin Emre Akca | `@4KCAQ` | Perspektif düzeltme ve ROI çıkarımı (`src/test_warp.py`), ara işlem görselleştirme (`src/pipeline_gorsel.py`), etiket doğrulama aracı (`src/dogrula.py`) |
| Elif Cerit | `@ceritelif` | Hibrit doluluk tespiti modülü (`src/detect_occupancy.py`) ve deneysel sonuçların raporlanması (`Rapor.md`) |
| Nisanur Çakallı | `@nisanurcakalli98` | Yöntem karşılaştırma, F1/MAE ve Canny eşik analizi (`src/karsilastir.py`), literatür taraması (`Literatur.md`) ve proje kılavuzu (`README.md`) |

---

## Yöntem Özeti

Sistem 4 temel aşamadan oluşan klasik bir görüntü işleme hattı (pipeline) kullanır:

1. **Referans Yüzey Tespiti ve Perspektif Düzeltme (`src/test_warp.py`):**
   - Görüntü **BGR** uzayından **CIELAB** renk uzayına dönüştürülerek beyaz A4 otopark şablonu arka plandan ayrıştırılır.
   - Kontur ve çokgen yaklaşıklığı ile kağıdın 4 köşesi bulunur; `cv2.getPerspectiveTransform` ve `cv2.warpPerspective` uygulanarak görüntü sabit **600x900 piksel** kuşbakışı (ortografik) görünüme hizalanır.
2. **Bölme Ayrıştırma (ROI Extraction):**
   - Düzleştirilmiş 600x900 görüntü, 3 satır ve 2 sütundan oluşan **6 adet 300x300 piksellik** park bölmesine ayrılır. Dış çerçeve sızıntılarını önlemek için kenarlardan güvenlik payı kırpılır.
3. **Çok Kriterli Özellik Çıkarımı ve Doluluk Kararı (`src/detect_occupancy.py`):**
   - **Canny Kenar Yoğunluğu (`edge_r`):** Nesne sınırlarındaki keskin geçişleri yakalar.
   - **HSV Renk Doygunluğu (`sat_r`):** Beyaz/gri kâğıt zemin üzerindeki renkli veya metalik yansımalı nesneleri ayrıştırır.
   - **CIELAB Arka Plan Farkı (`diff_r`):** Boş referans görüntü (`data/dev/ref_bos.jpeg`) ile mevcut kare arasındaki kromatik farkı ölçerek gölge etkisini azaltır.
   - **İç İlgi Bölgesi (Inner ROI) Kontrolü (`inner_sat`, `inner_edge`):** Park çizgisine yakın duran veya çizgiyi taşan nesnelerin doğru sınıflandırılmasını destekler.
4. **Performans Değerlendirme ve Karşılaştırma (`src/karsilastir.py`):**
   - Sadece Kenar (Canny), Sadece Renk (HSV), Sadece Arka Plan Farkı (LAB) ve Hibrit Model yaklaşımları; **Bölme Doğruluğu, F1 Skoru ve Boş Yer MAE** metrikleriyle kıyaslanır.
   - Farklı Canny eşik değerleri için duyarlılık taraması ve sahne koşullarına (`normal`, `golge`, `tasma`, `acili`) göre başarım özeti üretilir.

---

## Kurulum

```bash
# 1. Repoyu klonlayın
git clone <repo-url>
cd <repo-klasoru>

# 2. Sanal ortam oluşturun ve aktif edin (Windows)
python -m venv otopark_env
otopark_env\Scripts\activate

# 3. Gerekli kütüphaneleri yükleyin
pip install -r requirements.txt
```

---

## Çalıştırma Komutları

Tüm komutları projenin ana (kök) dizininden çalıştırın:

```bash
# Etiket doğrulama ve data/labels.csv kontrolü
python src/dogrula.py

# Perspektif düzeltme ve 6 bölme (ROI) testi
python src/test_warp.py

# Ara işlem görsellerinin ve son doluluk çıktılarının (results/) üretilmesi
python src/pipeline_gorsel.py

# Yöntem karşılaştırması (F1, MAE), Canny eşik analizi ve koşul bazlı özet
python src/karsilastir.py
```

---

## Veri Erişimi ve Klasör Yapısı

Veri seti geliştirme (`dev`) ve test (`test`) olarak iki kümeye ayrılmıştır. Görüntüler ve etiket dosyası proje içindeki `data/` dizininde yer alır:

```text
├── data/
│   ├── dev/
│   │   ├── ref_bos.jpeg      # Arka plan farkı için boş referans görüntü
│   │   └── ...               # Geliştirme ve kalibrasyon görüntüleri
│   ├── test/
│   │   └── ...               # Değerlendirme (test) görüntüleri
│   └── labels.csv            # Her görüntü için kume, dosya_adi, kosul ve p1..p6 (0/1) etiketleri
├── results/                  # Ara işlem ve son doluluk görsel çıktıları
├── src/                      # Python kaynak kodları
├── Literatur.md              # İlgili akademik çalışmalar ve yöntem değerlendirmesi
├── Rapor.md                  # Deneysel sonuçlar ve hata analizi raporu
└── YapayZeka.md              # Yapay zekâ kullanım kayıtları
```

---

## Bilinen Sınırlamalar

- **Ağır Gölge ve Parlama:** Çok koyu ve keskin kenarlı gölgeler veya metal nesnelerdeki aşırı ışık parlamaları kenar yoğunluğu ve renk doygunluğu eşiklerini zorlayabilir.
- **Park Çizgisini Taşan Nesneler:** Bir bölmeden yan bölmeye ciddi oranda taşan büyük nesneler, komşu boş bölmede yanlış pozitif (FP) üretebilir.
- **Arka Plan Kontrastı:** Perspektif düzeltme adımı beyaz A4 kâğıdın masa yüzeyinden ayrışmasına dayandığı için, çok açık renkli veya beyaz masa yüzeylerinde köşe tespiti zayıflayabilir.
- **Aşırı Eğik Çekim Açıları:** Çok düşük açılardan yapılan çekimlerde nesnelerin perspektif izdüşümü komşu bölmelerin üzerine düşebilir.
- **Referans Görüntü Bağımlılığı:** Arka plan farkı bileşeni (`diff_r`), çekim ortamındaki ışık rengi büyük ölçüde değiştiğinde `ref_bos.jpeg` ile uyumsuzluk yaşayabilir.
