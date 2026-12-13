import cv2
import numpy as np
import pandas as pd
import os
from test_warp import warp_parking_lot, WARP_WIDTH, WARP_HEIGHT
from detect_occupancy import extract_cell_features


def detect_condition(row, fname):
    """Görüntünün sahne koşulunu (normal, golge, tasma, acili) belirler."""
    if "kosul" in row.index and pd.notna(row["kosul"]):
        val = str(row["kosul"]).strip().lower()
        if val in ("normal", "golge", "tasma", "acili"):
            return val
    name_low = fname.lower()
    if "golge" in name_low or "gölge" in name_low:
        return "golge"
    if "tasma" in name_low or "taşma" in name_low:
        return "tasma"
    if "acili" in name_low or "açılı" in name_low or "aci" in name_low:
        return "acili"
    return "normal"


def init_metric_bucket():
    return {
        "tp": 0,
        "fp": 0,
        "fn": 0,
        "correct_slots": 0,
        "total_slots": 0,
        "exact_imgs": 0,
        "total_imgs": 0,
        "empty_abs_err": 0,
    }


def update_metrics(bucket, preds, gt):
    matches = 0
    for p, g in zip(preds, gt):
        if p == g:
            matches += 1
        if p == 1 and g == 1:
            bucket["tp"] += 1
        elif p == 1 and g == 0:
            bucket["fp"] += 1
        elif p == 0 and g == 1:
            bucket["fn"] += 1

    gt_empty = gt.count(0)
    pred_empty = preds.count(0)

    bucket["correct_slots"] += matches
    bucket["total_slots"] += len(gt)
    bucket["total_imgs"] += 1
    bucket["empty_abs_err"] += abs(gt_empty - pred_empty)
    if matches == len(gt):
        bucket["exact_imgs"] += 1


def compute_scores(bucket):
    if bucket["total_slots"] == 0 or bucket["total_imgs"] == 0:
        return 0.0, 0.0, 0.0, 0.0

    slot_acc = (bucket["correct_slots"] / bucket["total_slots"]) * 100.0
    img_acc = (bucket["exact_imgs"] / bucket["total_imgs"]) * 100.0

    tp, fp, fn = bucket["tp"], bucket["fp"], bucket["fn"]
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0

    empty_mae = bucket["empty_abs_err"] / bucket["total_imgs"]
    return slot_acc, img_acc, f1, empty_mae


def evaluate_methods(warped_img, ref_warped, canny_thresholds=(0.025, 0.032, 0.038, 0.045, 0.055)):
    """
    Aynı görüntü üzerindeki 6 bölme için 4 farklı yöntemin tahminlerini
    ve Canny eşik parametre taraması sonuçlarını döndürür.
    """
    cell_w = WARP_WIDTH // 2
    cell_h = WARP_HEIGHT // 3

    preds_edge = []
    preds_sat = []
    preds_diff = []
    preds_hybrid = []
    preds_canny_sweep = {th: [] for th in canny_thresholds}

    for row in range(3):
        for col in range(2):
            x1, y1 = col * cell_w, row * cell_h
            x2, y2 = x1 + cell_w, y1 + cell_h

            cell = warped_img[y1:y2, x1:x2]
            ref_cell = ref_warped[y1:y2, x1:x2]

            edge_r, sat_r, diff_r, inner_sat, inner_edge = extract_cell_features(cell, ref_cell, row, col)

            # Yöntem 1: Sadece Kenar Yoğunluğu
            preds_edge.append(1 if edge_r > 0.038 else 0)

            # Canny Eşik Parametre Taraması
            for th in canny_thresholds:
                preds_canny_sweep[th].append(1 if edge_r > th else 0)

            # Yöntem 2: Sadece Renk Doygunluğu
            preds_sat.append(1 if sat_r > 0.015 else 0)

            # Yöntem 3: Sadece Arka Plan Farkı (LAB)
            preds_diff.append(1 if diff_r > 0.110 else 0)

            # Yöntem 4: Geliştirilen Hibrit Model
            is_hybrid = (
                (sat_r > 0.015) or
                (inner_sat > 0.022) or
                (inner_edge > 0.085 and diff_r > 0.035) or
                (diff_r > 0.110 and edge_r > 0.020) or
                (edge_r > 0.038 and diff_r > 0.045)
            )
            preds_hybrid.append(1 if is_hybrid else 0)

    methods_out = {
        "1. Sadece Kenar (Canny)": preds_edge,
        "2. Sadece Renk (HSV)": preds_sat,
        "3. Sadece Fark (LAB)": preds_diff,
        "4. Hibrit Model (Önerilen)": preds_hybrid,
    }
    return methods_out, preds_canny_sweep


def main():
    csv_path = "data/labels.csv"
    ref_path = "data/dev/ref_bos.jpeg"

    if not os.path.exists(csv_path):
        print(f"[HATA] Karşılaştırma yapabilmek için '{csv_path}' dosyası gereklidir.")
        print("Önce 'python src/dogrula.py' çalıştırarak etiketleri oluşturun.")
        return

    ref_img = cv2.imread(ref_path)
    if ref_img is None:
        print(f"[HATA] Referans görüntü okunamadı: {ref_path}")
        return

    ref_warped, _ = warp_parking_lot(ref_img)
    if ref_warped is None:
        print("[HATA] Referans görüntü köşeleri bulunamadı!")
        return

    df = pd.read_csv(csv_path)
    methods = [
        "1. Sadece Kenar (Canny)",
        "2. Sadece Renk (HSV)",
        "3. Sadece Fark (LAB)",
        "4. Hibrit Model (Önerilen)",
    ]
    canny_thresholds = (0.025, 0.032, 0.038, 0.045, 0.055)
    conditions = ("normal", "golge", "tasma", "acili")

    stats = {m: init_metric_bucket() for m in methods}
    canny_stats = {th: init_metric_bucket() for th in canny_thresholds}
    cond_stats = {c: init_metric_bucket() for c in conditions}

    for _, row in df.iterrows():
        split = str(row["kume"]).strip()
        fname = str(row["dosya_adi"]).strip()
        img_path = os.path.join("data", split, fname)

        if not os.path.exists(img_path):
            continue

        img = cv2.imread(img_path)
        if img is None:
            continue

        warped, _ = warp_parking_lot(img)
        if warped is None:
            continue

        gt = [int(row[f"p{i}"]) for i in range(1, 7)]
        cond = detect_condition(row, fname)
        results, canny_sweep = evaluate_methods(warped, ref_warped, canny_thresholds)

        for m in methods:
            update_metrics(stats[m], results[m], gt)

        for th in canny_thresholds:
            update_metrics(canny_stats[th], canny_sweep[th], gt)

        if cond in cond_stats:
            update_metrics(cond_stats[cond], results["4. Hibrit Model (Önerilen)"], gt)

    # 1. Yöntemler Arası Karşılaştırma Tablosu
    print("\n" + "=" * 102)
    print(f"{'YÖNTEM / YAKLAŞIM':<30} | {'BÖLME DOĞR.':<18} | {'TAM GÖRÜNTÜ':<16} | {'F1 SKORU':<10} | {'BOŞ YER MAE':<12}")
    print("=" * 102)
    for m in methods:
        s = stats[m]
        if s["total_slots"] == 0:
            continue
        slot_acc, img_acc, f1, empty_mae = compute_scores(s)
        slot_str = f"%{slot_acc:.2f} ({s['correct_slots']}/{s['total_slots']})"
        img_str = f"%{img_acc:.2f} ({s['exact_imgs']}/{s['total_imgs']})"
        print(f"{m:<30} | {slot_str:<18} | {img_str:<16} | {f1:<10.4f} | {empty_mae:<12.4f}")
    print("=" * 102)

    # 2. Canny Eşik Duyarlılık Analizi
    print("\n" + "=" * 78)
    print("CANNY EŞİK DUYARLILIK ANALİZİ (Sadece Kenar Yoğunluğu)")
    print("=" * 78)
    print(f"{'CANNY EŞİĞİ (edge_r)':<22} | {'BÖLME DOĞR.':<18} | {'F1 SKORU':<12} | {'BOŞ YER MAE':<12}")
    print("-" * 78)
    for th in canny_thresholds:
        s = canny_stats[th]
        if s["total_slots"] == 0:
            continue
        slot_acc, _, f1, empty_mae = compute_scores(s)
        slot_str = f"%{slot_acc:.2f} ({s['correct_slots']}/{s['total_slots']})"
        print(f"{th:<22.3f} | {slot_str:<18} | {f1:<12.4f} | {empty_mae:<12.4f}")
    print("=" * 78)

    # 3. Sahne Koşulu Bazlı Başarım Özeti (Hibrit Model)
    print("\n" + "=" * 86)
    print("SAHNE KOŞULU BAZLI BAŞARIM ÖZETİ (4. Hibrit Model)")
    print("=" * 86)
    print(f"{'KOŞUL':<12} | {'GÖRÜNTÜ':<10} | {'BÖLME DOĞR.':<18} | {'F1 SKORU':<12} | {'BOŞ YER MAE':<12}")
    print("-" * 86)
    for c in conditions:
        s = cond_stats[c]
        if s["total_imgs"] == 0:
            print(f"{c:<12} | {0:<10} | {'Veri yok':<18} | {'-':<12} | {'-':<12}")
            continue
        slot_acc, _, f1, empty_mae = compute_scores(s)
        slot_str = f"%{slot_acc:.2f} ({s['correct_slots']}/{s['total_slots']})"
        print(f"{c:<12} | {s['total_imgs']:<10} | {slot_str:<18} | {f1:<12.4f} | {empty_mae:<12.4f}")
    print("=" * 86 + "\n")


if __name__ == "__main__":
    main()
