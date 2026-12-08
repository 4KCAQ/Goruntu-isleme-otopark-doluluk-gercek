# Veri Seti ve Etiketleme Dokümantasyonu (`data/`)

Bu klasör, **Konu 08: Masaüstü Otopark Doluluk Tespiti** projesi kapsamında ekip üyeleri tarafından oluşturulan ve etiketlenen veri setini içermektedir.

---

## 1. Veri Toplama Planı ve Çekim Koşulları

* **Fiziksel Şablon:** Standart beyaz A4 kağıt üzerine siyah kalemle 3 satır 2 sütun düzeninde toplam **6 adet eş boyutlu park bölmesi** çizilmiştir.
* **Hedef Nesneler:** Park yerlerinin doluluğunu simüle etmek amacıyla farklı boyut ve metalik/renk özelliklerine sahip oyuncak arabalar kullanılmıştır.
* **Çekim Ekipmanı:** Akıllı telefon kamerası ile elde ve sabit üstten açılardan fotoğraflar çekilmiştir.
* **Değişken Koşullar:** Modelin dayanıklılığını ölçmek amacıyla çekimler şu 3 farklı koşulda gerçekleştirilmiştir:
  1. **Normal Aydınlatma / Dik Açı (`normal`):** Oda ışığı altında doğrudan üstten çekimler.
  2. **Gölgeli / Düşük Kontrastlı Ortam (`golge`):** Kağıt üzerine kısmi gölge düşen ve ışık şiddetinin değiştiği çekimler.
  3. **Eğik Perspektif / Farklı Bakış Açısı (`acili`):** Kameranın kağıda belirli bir açıyla baktığı, perspektif bozulması içeren çekimler.
* **Negatif ve Zorlayıcı Örnekler:** Tüm bölmelerin tamamen boş olduğu referans görüntü (`ref_bos.jpeg`) ile park bölmesi iç çizgilerine yakın duran veya çizgiye temas eden nesne dizilimleri veri setine dahil edilmiştir.

---

## 2. Veri Kümesi Ayrımı (%70 Geliştirme / %30 Son Test)

Adil değerlendirme ve aşırı uyumun (overfitting) önlenmesi amacıyla veri seti baştan iki bağımsız kümeye ayrılmıştır:

* **`data/dev/` (Geliştirme Kümesi - ~%70):** Renk uzayı dönüşümü, Canny kenar yoğunluğu, HSV doygunluk ve CIELAB fark eşiklerinin kalibrasyonu için kullanılmıştır. Ayrıca arka plan farkı hesabında kullanılan boş referans görüntüsü (`ref_bos.jpeg`) bu dizinde yer alır.
* **`data/test/` (Son Test Kümesi - ~%30):** Geliştirme aşamasında görülmeyen farklı nesne dizilimleri ve zorlayıcı ışık/açı çekimlerinden oluşur. Parametreler test kümesine göre değiştirilmemiştir.

---

## 3. Etiket Biçimi (`labels.csv`)

Her görüntünün gerçek doluluk durumu **`data/labels.csv`** dosyasında satır bazlı olarak tutulmaktadır. Etiketleme işlemi `src/dogrula.py` aracı ile görsel olarak kontrol edilerek doğrulanmıştır.

* **Sınıf Değerleri:**
  * `0`: Park bölmesi **BOŞ**
  * `1`: Park bölmesi **DOLU**
* **Bölme Sıralaması:** Kuşbakışı düzeltilmiş görüntüde (600x900) soldan sağa ve yukarıdan aşağıya doğru sıralanır:
  * `p1`: Sol-Üst | `p2`: Sağ-Üst
  * `p3`: Sol-Orta | `p4`: Sağ-Orta
  * `p5`: Sol-Alt | `p6`: Sağ-Alt

### Örnek `labels.csv` Formatı
```csv
kume,dosya_adi,p1,p2,p3,p4,p5,p6
dev,img_01_normal.jpeg,1,0,1,0,0,1
test,test_01_golge.jpeg,1,1,1,1,1,1