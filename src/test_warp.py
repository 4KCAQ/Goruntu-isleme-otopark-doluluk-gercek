import cv2
import numpy as np
import os

WARP_WIDTH = 600
WARP_HEIGHT = 900


def order_points(pts):
    """4 köşe noktasını [sol-üst, sağ-üst, sağ-alt, sol-alt] sırasına dizer."""
    rect = np.zeros((4, 2), dtype="float32")
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]  # Sol-üst
    rect[2] = pts[np.argmax(s)]  # Sağ-alt

    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]  # Sağ-üst
    rect[3] = pts[np.argmax(diff)]  # Sol-alt
    return rect


def find_paper_corners(image):
    """
    Beyaz kağıdı ahşap masadan ayırır. Özellikle alçak açılı perspektif
    fotoğraflardaki yamuk (trapezoid) kağıdın 4 gerçek köşesini satır bazlı
    genişlik/sınır analiziyle kesin olarak çıkarır.
    """
    h, w = image.shape[:2]
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)

    # Beyaz kağıt skoru: Parlak (L yüksek) ve sarı/kahverengi değil (B düşük)
    paper_score = cv2.subtract(L, B)
    blurred = cv2.GaussianBlur(paper_score, (7, 7), 0)
    otsu_val, _ = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    _, mask = cv2.threshold(blurred, min(250, otsu_val + 8), 255, cv2.THRESH_BINARY)

    # Üst arka plan duvar/ışık yansımalarını ele (kağıt masanın üzerindedir)
    mask[:int(h * 0.18), :] = 0

    kernel_close = cv2.getStructuringElement(cv2.MORPH_RECT, (35, 35))
    mask_closed = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel_close)
    kernel_open = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
    mask_clean = cv2.morphologyEx(mask_closed, cv2.MORPH_OPEN, kernel_open)

    contours, _ = cv2.findContours(mask_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None

    valid_contours = [c for c in contours if cv2.contourArea(c) > (w * h * 0.06)]
    if not valid_contours:
        return None

    # Alt-orta merkeze en yakın ana kağıt konturunu seç
    img_center = np.array([w / 2.0, h * 0.60])
    def contour_score(c):
        M = cv2.moments(c)
        if M["m00"] == 0:
            return 0
        cx, cy = M["m10"] / M["m00"], M["m01"] / M["m00"]
        dist = np.linalg.norm(np.array([cx, cy]) - img_center)
        return cv2.contourArea(c) / (1.0 + dist * 0.015)

    largest_contour = max(valid_contours, key=contour_score)

    # Seçilen kağıt konturunu temiz bir maskeye çiz ve satır bazlı kenar doğrularını bul
    paper_mask = np.zeros((h, w), dtype=np.uint8)
    cv2.drawContours(paper_mask, [cv2.convexHull(largest_contour)], -1, 255, -1)

    ys, xs = np.where(paper_mask > 0)
    if len(ys) == 0:
        return None

    y_min, y_max = ys.min(), ys.max()
    band_h = max(10, int((y_max - y_min) * 0.12))

    # Üst şerit (y_min .. y_min + band_h) ve alt şerit (y_max - band_h .. y_max)
    top_band_ys, top_band_xs = np.where(paper_mask[y_min:y_min + band_h, :] > 0)
    bot_band_ys, bot_band_xs = np.where(paper_mask[y_max - band_h:y_max + 1, :] > 0)

    if len(top_band_xs) > 0 and len(bot_band_xs) > 0:
        tl = [np.percentile(top_band_xs, 2), y_min]
        tr = [np.percentile(top_band_xs, 98), y_min]
        bl = [np.percentile(bot_band_xs, 2), y_max]
        br = [np.percentile(bot_band_xs, 98), y_max]
        return np.array([tl, tr, br, bl], dtype="float32")

    hull = cv2.convexHull(largest_contour)
    return order_points(hull.reshape(-1, 2))


def warp_parking_lot(image, allow_auto_rotate=False):
    """Görüntüdeki kağıdı 600x900 dikey kuşbakışı görünüme dönüştürür."""
    corners = find_paper_corners(image)
    if corners is None:
        return None, None

    dst = np.array([
        [0, 0],
        [WARP_WIDTH - 1, 0],
        [WARP_WIDTH - 1, WARP_HEIGHT - 1],
        [0, WARP_HEIGHT - 1]
    ], dtype="float32")

    M = cv2.getPerspectiveTransform(corners, dst)
    warped = cv2.warpPerspective(image, M, (WARP_WIDTH, WARP_HEIGHT))
    return warped, corners