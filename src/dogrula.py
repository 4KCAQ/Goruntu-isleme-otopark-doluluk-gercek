import cv2
import numpy as np
import pandas as pd
import os
from test_warp import warp_parking_lot, WARP_WIDTH, WARP_HEIGHT
from detect_occupancy import predict_occupancy, draw_predictions


def main():
    ref_path = "data/dev/ref_bos.jpeg"
    csv_path = "data/labels.csv"
    out_dir = "outputs/results"
    os.makedirs(out_dir, exist_ok=True)

    ref_img = cv2.imread(ref_path)
    if ref_img is None:
        print(f"[HATA] Referans görüntü okunamadı: {ref_path}")
        return

    ref_warped, _ = warp_parking_lot(ref_img)
    if ref_warped is None:
        print("[HATA] Referans görüntü köşeleri bulunamadı!")
        return

    valid_exts = (".jpg", ".jpeg", ".png", ".bmp")
    records = []

    total_images = 0
    exact_correct = 0
    total_slots = 0
    correct_slots = 0

    print("\n" + "=" * 60)
    print("GÖRSEL DOĞRULAMA MODU BAŞLATILDI")
    print("Resim penceresi açıkken klavyeden:")
    print("  [E] veya [ENTER] -> Tahmin DOĞRU")
    print("  [H]              -> Tahmin HATALI (Doğrusunu gir)")
    print("  [Q] veya [ESC]   -> Çıkış ve Sonuçları Göster")
    print("=" * 60 + "\n")

    quit_flag = False

    for split in ["dev", "test"]:
        if quit_flag:
            break
        split_dir = os.path.join("data", split)
        if not os.path.exists(split_dir):
            continue

        image_files = sorted([
            f for f in os.listdir(split_dir)
            if f.lower().endswith(valid_exts) and f.lower() != "ref_bos.jpeg"
        ])

        for fname in image_files:
            img_path = os.path.join(split_dir, fname)
            img = cv2.imread(img_path)
            if img is None:
                continue

            warped, _ = warp_parking_lot(img)
            if warped is None:
                print(f"[ATLANDI] Köşe bulunamadı: {fname}")
                continue

            preds, _ = predict_occupancy(warped, ref_warped)
            vis = draw_predictions(warped, preds)

            # Üst bilgi bandı ekle
            info_bar = np.zeros((70, WARP_WIDTH, 3), dtype=np.uint8)
            cv2.putText(info_bar, f"{split.upper()} / {fname} | Tahmin: {preds}",
                        (10, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 2)
            cv2.putText(info_bar, "[E]: Dogru   [H]: Hatali   [Q]: Cikis",
                        (10, 56), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 255), 2)

            display_img = np.vstack([info_bar, vis])
            cv2.imshow("Otopark Tahmin Dogrulama", display_img)

            while True:
                key = cv2.waitKey(0) & 0xFF
                if key in [ord('e'), ord('E'), 13, 32]:  # E, Enter veya Space -> Doğru
                    gt = preds.copy()
                    total_images += 1
                    exact_correct += 1
                    total_slots += 6
                    correct_slots += 6
                    print(f"[DOĞRU]  {split}/{fname} -> {preds}")
                    break

                elif key in [ord('h'), ord('H')]:  # H -> Hatalı
                    print(f"[HATALI] {split}/{fname} | Sistem Tahmini: {preds}")
                    while True:
                        raw = input("   -> Gerçek dizilimi boşluksuz 6 hane yazın (Örn: 101001): ").strip()
                        if len(raw) == 6 and all(c in "01" for c in raw):
                            gt = [int(c) for c in raw]
                            break
                        print("   Hatalı giriş! Sadece 6 adet 0 veya 1 girin (Örn: 100110).")

                    matches = sum(1 for p, g in zip(preds, gt) if p == g)
                    total_images += 1
                    total_slots += 6
                    correct_slots += matches
                    break

                elif key in [ord('q'), ord('Q'), 27]:  # Q veya ESC -> Çıkış
                    quit_flag = True
                    break

            if quit_flag:
                break

            records.append({
                "kume": split,
                "dosya_adi": fname,
                "p1": gt[0], "p2": gt[1], "p3": gt[2],
                "p4": gt[3], "p5": gt[4], "p6": gt[5]
            })

            # İşaretli görseli kaydet
            final_vis = draw_predictions(warped, preds, gt)
            cv2.imwrite(os.path.join(out_dir, f"{split}_{fname}"), final_vis)

    cv2.destroyAllWindows()

    if total_images > 0:
        slot_acc = (correct_slots / total_slots) * 100
        img_acc = (exact_correct / total_images) * 100

        print("\n" + "=" * 60)
        print(f"DEĞERLENDİRME TAMAMLANDI ({total_images} Fotoğraf / {total_slots} Park Yeri)")
        print(f"Bölme Bazlı Doğruluk : %{slot_acc:.2f} ({correct_slots}/{total_slots})")
        print(f"Tam Görüntü Doğruluğu: %{img_acc:.2f} ({exact_correct}/{total_images})")
        print("=" * 60)

        # labels.csv dosyasını otomatik kaydet
        df = pd.DataFrame(records)
        df.to_csv(csv_path, index=False)
        print(f"[KAYDEDİLDİ] Doğrulanmış etiketler '{csv_path}' dosyasına yazıldı.")


if __name__ == "__main__":
    main()