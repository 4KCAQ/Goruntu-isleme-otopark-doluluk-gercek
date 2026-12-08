import cv2
import numpy as np
import os
from test_warp import warp_parking_lot, WARP_WIDTH, WARP_HEIGHT
from detect_occupancy import predict_occupancy, draw_predictions


def save_pipeline_steps(sample_path, ref_path="data/dev/ref_bos.jpeg", out_dir="outputs/pipeline_steps"):
    os.makedirs(out_dir, exist_ok=True)

    img = cv2.imread(sample_path)
    ref_img = cv2.imread(ref_path)
    if img is None or ref_img is None:
        print("[HATA] Örnek görüntü veya referans görüntü okunamadı!")
        return

    # 1. Orijinal Görüntü & Tespit Edilen 4 Köşe Noktası
    warped, corners = warp_parking_lot(img)
    ref_warped, _ = warp_parking_lot(ref_img)
    if warped is None or corners is None:
        print("[HATA] Köşeler tespit edilemedi!")
        return

    step1_corners = img.copy()
    pts = corners.astype(int)
    cv2.polylines(step1_corners, [pts], isClosed=True, color=(0, 255, 0), thickness=5)
    labels = ["Sol-Ust", "Sag-Ust", "Sag-Alt", "Sol-Alt"]
    for i, (x, y) in enumerate(pts):
        cv2.circle(step1_corners, (x, y), 14, (0, 0, 255), -1)
        cv2.putText(step1_corners, labels[i], (x + 15, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 3)

    # 2. Kuşbakışı Perspektif Düzeltme (600x900)
    step2_warped = warped.copy()

    # 3. LAB Renk Farkı / Eşiklenmiş İkili Maske (Arka Plan Ayrımı)
    lab_img = cv2.cvtColor(warped, cv2.COLOR_BGR2LAB)
    lab_ref = cv2.cvtColor(ref_warped, cv2.COLOR_BGR2LAB)
    diff_a = cv2.absdiff(lab_img[:, :, 1], lab_ref[:, :, 1])
    diff_b = cv2.absdiff(lab_img[:, :, 2], lab_ref[:, :, 2])
    color_diff = cv2.add(diff_a, diff_b)
    _, step3_mask = cv2.threshold(color_diff, 22, 255, cv2.THRESH_BINARY)

    # 4. Canny Kenar Haritası
    gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    step4_canny = cv2.Canny(blurred, 60, 160)

    # 5. Nihai Doluluk Sonucu (Kırmızı=Dolu, Yeşil=Boş)
    preds, _ = predict_occupancy(warped, ref_warped)
    step5_final = draw_predictions(warped, preds)

    # Tüm adımları ayrı ayrı rapor kalitesinde kaydet
    cv2.imwrite(os.path.join(out_dir, "1_kose_tespiti.jpg"), step1_corners)
    cv2.imwrite(os.path.join(out_dir, "2_kusbakisi_warp.jpg"), step2_warped)
    cv2.imwrite(os.path.join(out_dir, "3_lab_ikili_maske.jpg"), step3_mask)
    cv2.imwrite(os.path.join(out_dir, "4_canny_kenar.jpg"), step4_canny)
    cv2.imwrite(os.path.join(out_dir, "5_nihai_sonuc.jpg"), step5_final)

    # Rapor ve sunum için 5 adımı tek bir yatay şemada birleştir
    s1_resized = cv2.resize(step1_corners, (WARP_WIDTH, WARP_HEIGHT))
    s3_bgr = cv2.cvtColor(step3_mask, cv2.COLOR_GRAY2BGR)
    s4_bgr = cv2.cvtColor(step4_canny, cv2.COLOR_GRAY2BGR)

    combined = np.hstack([s1_resized, step2_warped, s3_bgr, s4_bgr, step5_final])
    cv2.imwrite(os.path.join(out_dir, "0_tum_adimlar_ozet.jpg"), combined)

    print(f"[BAŞARILI] Tüm işlem adımları '{out_dir}' klasörüne kaydedildi!")
    print(f"Tahmin Dizilimi: {preds}")


if __name__ == "__main__":
    # data/test içindeki ilk fotoğrafı otomatik seçer (istersen dosya adını elle yazabilirsin)
    test_dir = "data/test"
    valid_exts = (".jpg", ".jpeg", ".png")
    sample_files = sorted([f for f in os.listdir(test_dir) if f.lower().endswith(valid_exts)])

    if sample_files:
        secilen_foto = os.path.join(test_dir, sample_files[0])
        print(f"İşlenen örnek fotoğraf: {secilen_foto}")
        save_pipeline_steps(secilen_foto)
    else:
        print("[HATA] data/test klasöründe fotoğraf bulunamadı!")