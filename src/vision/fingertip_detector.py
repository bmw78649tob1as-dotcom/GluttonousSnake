import cv2
import math


def detect_fingertip(hand_mask, center):
    if hand_mask is None or center is None:
        return None

    contours, _ = cv2.findContours(hand_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contours:
        return None

    cnt = max(contours, key=cv2.contourArea)
    cx, cy = center

    points = []
    for p in cnt:
        x, y = p[0]
        points.append((x, y))

    candidates = []
    for x, y in points:
        dx = x - cx
        dy = y - cy
        dist2 = dx * dx + dy * dy
        if y > cy:
            continue
        candidates.append((x, y, dist2))

    if not candidates:
        for x, y in points:
            dx = x - cx
            dy = y - cy
            dist2 = dx * dx + dy * dy
            candidates.append((x, y, dist2))

    max_dist2 = 0.0
    for _, _, d2 in candidates:
        if d2 > max_dist2:
            max_dist2 = d2

    if max_dist2 == 0:
        return None

    threshold = max_dist2 * 0.6

    best = None
    for x, y, d2 in candidates:
        if d2 < threshold:
            continue
        if best is None or y < best[1]:
            best = (x, y)

    if best is None:
        x, y, _ = max(candidates, key=lambda t: t[2])
        return int(x), int(y)

    return int(best[0]), int(best[1])
