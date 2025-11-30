import cv2
import numpy as np

from src import config
from src.vision import skin_color_model
from src.vision import morphology
from src.vision import ccl


def segment_hand_fast(frame_bgr):
    skin_mask = skin_color_model.color_threshold(frame_bgr)
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(skin_mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)

    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(mask)
    if num_labels <= 1:
        return   mask, None

    h, w = mask.shape
    best_label = None
    best_area = 0

    for label in range(1, num_labels):
        x0, y0, bw, bh, area = stats[label]
        cx, cy = centroids[label]

        if area < 1500:
            continue
        if area > h * w * 0.6:
            continue
        if cy < h * 0.2:
            continue

        if area > best_area:
            best_area = area
            best_label = label

    if best_label is None:
        return mask, None

    hand_mask = np.zeros_like(mask)
    hand_mask[labels == best_label] = 255

    cx, cy = centroids[best_label]
    center = (int(cx), int(cy))
    return hand_mask, center


def segment_hand_slow(frame_bgr):
    skin_mask = skin_color_model.color_threshold(frame_bgr)

    kernel = np.ones((3, 3), np.uint8)
    mask = morphology.opening(skin_mask, kernel, iterations=1)
    mask = morphology.closing(mask, kernel, iterations=1)

    h, w = mask.shape
    num_labels, labels, stats, centroids = ccl.connected_components(mask)
    if num_labels <= 1:
        return mask, None

    best_label = None
    best_area = 0

    for label in range(1, num_labels):
        x0, y0, bw, bh, area = stats[label]
        cx, cy = centroids[label]

        if area < 1500:
            continue
        if area > h * w * 0.6:
            continue
        if cy < h * 0.2:
            continue

        if area > best_area:
            best_area = area
            best_label = label

    if best_label is None:
        return mask, None

    hand_mask = np.zeros_like(mask)
    hand_mask[labels == best_label] = 255

    cx, cy = centroids[best_label]
    center = (int(cx), int(cy))
    return hand_mask, center


def segment_hand(frame_bgr):
    if config.USE_SLOW_HANDMADE:
        return segment_hand_slow(frame_bgr)
    else:
        return segment_hand_fast(frame_bgr)
