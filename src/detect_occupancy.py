import cv2
import numpy as np
import pandas as pd
import os
from test_warp import warp_parking_lot, WARP_WIDTH, WARP_HEIGHT

# Kalibrasyon Eşikleri
EDGE_THRESH = 0.038       # Canny kenar piksel oranı eşiği
SAT_THRESH = 0.022        # Renkli (doygun) piksel oranı eşiği
DIFF_THRESH = 0.110       # Referans boş görüntüden fark oranı eşiği


def extract_cell_features(cell_bgr, ref_cell_bgr, row, col):
    """
    Tek bir park bölmesi (300x300) için dış masa sızıntısını engelleyen
    ve iç çizgi taşmalarını yakalayan görsel özellikleri çıkarır.
    """
    top_m = 20 if row == 0 else 5
    bot_m = 20 if row == 2 else 5
    left_m = 20 if col == 0 else 5
    right_m = 20 if col == 1 else 5

    roi = cell_bgr[top_m:-bot_m, left_m:-right_m]
    ref_roi = ref_cell_bgr[top_m:-bot_m, left_m:-right_m]
    total_pixels = roi.shape[0] * roi.shape[1]

    # 1. Canny Kenar Yoğunluğu
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 60, 160)
    edge_ratio = np.count_nonzero(edges) / total_pixels

    # 2. Renk Doygunluğu (HSV Saturation)
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    _, S, V = cv2.split(hsv)
    color_mask = (S > 55) & (V > 40)
    sat_ratio = np.count_nonzero(color_mask) / total_pixels

    # 3. Referans Arka Plan Farkı (LAB A-B renk farkı)
    lab_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2LAB)
    lab_ref = cv2.cvtColor(ref_roi, cv2.COLOR_BGR2LAB)
    diff_a = cv2.absdiff(lab_roi[:, :, 1], lab_ref[:, :, 1])
    diff_b = cv2.absdiff(lab_roi[:, :, 2], lab_ref[:, :, 2])
    color_diff = cv2.add(diff_a, diff_b)
    diff_ratio = np.count_nonzero(color_diff > 22) / total_pixels

    # 4. Sadece İÇ bölme çizgilerindeki (kağıt içi) taşma kontrolü
    b = 32
    inner_sat_list = []
    inner_edge_list = []
    if row > 0:
        inner_sat_list.append(color_mask[:b, :])
        inner_edge_list.append(edges[:b, :])
    if row < 2:
        inner_sat_list.append(color_mask[-b:, :])
        inner_edge_list.append(edges[-b:, :])
    if col > 0:
        inner_sat_list.append(color_mask[:, :b])
        inner_edge_list.append(edges[:, :b])
    if col < 1:
        inner_sat_list.append(color_mask[:, -b:])
        inner_edge_list.append(edges[:, -b:])

    max_inner_sat = max(np.count_nonzero(s) / s.size for s in inner_sat_list)
    max_inner_edge = max(np.count_nonzero(e) / e.size for e in inner_edge_list)

    return edge_ratio, sat_ratio, diff_ratio, max_inner_sat, max_inner_edge


def predict_occupancy(warped_img, ref_warped):
    """600x900 kuşbakışı görüntüdeki p1..p6 bölmeleri için [0/1, ...] tahmin listesi döndürür."""
    cell_w = WARP_WIDTH // 2
    cell_h = WARP_HEIGHT // 3

    predictions = []
    debug_info = []

    for row in range(3):
        for col in range(2):
            x1, y1 = col * cell_w, row * cell_h
            x2, y2 = x1 + cell_w, y1 + cell_h

            cell = warped_img[y1:y2, x1:x2]
            ref_cell = ref_warped[y1:y2, x1:x2]

            edge_r, sat_r, diff_r, inner_sat, inner_edge = extract_cell_features(cell, ref_cell, row, col)

            is_occupied = (
                (sat_r > 0.015) or
                (inner_sat > 0.022) or
                (inner_edge > 0.085 and diff_r > 0.035) or
                (diff_r > 0.110 and edge_r > 0.020) or
                (edge_r > 0.038 and diff_r > 0.045)
            )

            predictions.append(1 if is_occupied else 0)
            debug_info.append((edge_r, sat_r, diff_r))

    return predictions, debug_info


def draw_predictions(warped_img, preds, gt=None):
    """Tahmin sonuçlarını görüntü üzerine çizer (Yeşil=Boş, Kırmızı=Dolu)."""
    vis = warped_img.copy()
    cell_w = WARP_WIDTH // 2
    cell_h = WARP_HEIGHT // 3

    idx = 0
    for row in range(3):
        for col in range(2):
            x1, y1 = col * cell_w, row * cell_h
            x2, y2 = x1 + cell_w, y1 + cell_h

            pred = preds[idx]
            color = (0, 0, 255) if pred == 1 else (0, 200, 0)
            status = "DOLU" if pred == 1 else "BOS"

            cv2.rectangle(vis, (x1 + 6, y1 + 6), (x2 - 6, y2 - 6), color, 4)
            label = f"p{idx+1}:{status}"
            if gt is not None and gt[idx] != pred:
                label += f" (G:{gt[idx]})"  # Hatalıysa gerçek değerini parantez içinde yazar

            cv2.putText(vis, label, (x1 + 15, y1 + 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.85, color, 2)
            idx += 1
    return vis


def main():
    csv_path = "data/labels.csv"
    ref_path = "data/dev/ref_bos.jpeg"
    out_dir = "outputs/results"
    os.makedirs(out_dir, exist_ok=True)

    # Referans boş görüntüyü yükle ve kuşbakışına çevir
    ref_img = cv2.imread(ref_path)
    if ref_img is None:
        print(f"[KRİTİK HATA] Referans dosya okunamadı: {ref_path}")
        return

    ref_warped, _ = warp_parking_lot(ref_img)
    if ref_warped is None:
        print("[KRİTİK HATA] Referans görüntü (ref_bos.jpeg) köşeleri bulunamadı!")
        return

    # labels.csv varsa yükle (Büyük/küçük harf ve boşluk duyarsız eşleştirme)
    gt_dict = {}
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        for _, row in df.iterrows():
            kume_val = str(row["kume"]).strip().lower()
            dosya_val = str(row["dosya_adi"]).strip().lower()
            dosya_kok = os.path.splitext(dosya_val)[0]  # Uzantısız saf dosya adı

            vals = [int(row[f"p{i}"]) for i in range(1, 7)]
            gt_dict[(kume_val, dosya_val)] = vals
            gt_dict[(kume_val, dosya_kok)] = vals  # Uzantı farklıysa (.jpg/.jpeg) yakalamak için
    else:
        print(f"[BİLGİ] '{os.path.abspath(csv_path)}' yolunda CSV dosyası yok.\n")

    valid_exts = (".jpg", ".jpeg", ".png", ".bmp")

    for split in ["dev", "test"]:
        split_dir = os.path.join("data", split)
        if not os.path.exists(split_dir):
            continue

        image_files = sorted([
            f for f in os.listdir(split_dir)
            if f.lower().endswith(valid_exts) and f.lower() != "ref_bos.jpeg"
        ])

        total_slots = 0
        correct_slots = 0
        labeled_images = 0
        perfect_images = 0

        print("=" * 80)
        print(f"KLASÖR: {split.upper()} ({len(image_files)} Fotoğraf İşleniyor)")
        print("=" * 80)

        for fname in image_files:
            img_path = os.path.join(split_dir, fname)
            img = cv2.imread(img_path)
            if img is None:
                print(f"[UYARI] Görüntü okunamadı: {fname}")
                continue

            warped, _ = warp_parking_lot(img)
            if warped is None:
                print(f"[HATA] Köşe bulunamadı: {fname}")
                continue

            preds, _ = predict_occupancy(warped, ref_warped)

            # Önce tam adıyla, bulamazsa uzantısız adıyla ara
            fname_low = fname.lower()
            fname_kok = os.path.splitext(fname_low)[0]
            gt = gt_dict.get((split.lower(), fname_low)) or gt_dict.get((split.lower(), fname_kok))

            if gt is not None:
                matches = sum(1 for p, g in zip(preds, gt) if p == g)
                correct_slots += matches
                total_slots += 6
                labeled_images += 1
                if matches == 6:
                    perfect_images += 1
                    durum = "TAM DOĞRU"
                else:
                    durum = f"HATALI ({matches}/6)"

                print(f"  - {fname:<18} | Tahmin: {preds} | Doğru: {gt} | {durum}")
            else:
                print(f"  - {fname:<18} | Tahmin: {preds} | Doğru: [Etiket Yok]")

            # Görsel çıktıyı kaydet
            vis = draw_predictions(warped, preds, gt)
            cv2.imwrite(os.path.join(out_dir, f"{split}_{fname}"), vis)

        if labeled_images > 0:
            acc = (correct_slots / total_slots) * 100
            img_acc = (perfect_images / labeled_images) * 100
            print("-" * 80)
            print(f"Bölme Bazlı Doğruluk : %{acc:.2f} ({correct_slots}/{total_slots})")
            print(f"Tam Görüntü Doğruluğu: %{img_acc:.2f} ({perfect_images}/{labeled_images})")
        print()


if __name__ == "__main__":
    main()
