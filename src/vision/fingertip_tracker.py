import cv2
import math


class FingertipTracker:
    def __init__(self, patch_size=31, search_radius=30, reinit_distance=40):
        self.patch_size = patch_size
        self.search_radius = search_radius
        self.reinit_distance = reinit_distance
        self.template = None
        self.position = None

    def _crop_template(self, frame, center):
        h, w = frame.shape[:2]
        half = self.patch_size // 2
        cx, cy = center
        x1 = max(0, cx - half)
        y1 = max(0, cy - half)
        x2 = min(w, cx + half)
        y2 = min(h, cy + half)
        if x2 - x1 != self.patch_size or y2 - y1 != self.patch_size:
            return None
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        patch = gray[y1:y2, x1:x2]
        return patch

    def update_template(self, frame, detection):
        if detection is None:
            return

        patch = self._crop_template(frame, detection)
        if patch is None:
            return

        if self.position is None:
            self.template = patch
            self.position = detection
            return

        dx = detection[0] - self.position[0]
        dy = detection[1] - self.position[1]
        dist = math.hypot(dx, dy)

        if dist < self.reinit_distance:
            self.template = patch
            self.position = detection

    def track(self, frame):
        if self.template is None or self.position is None:
            return None
        h, w = frame.shape[:2]
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        half = self.template.shape[0] // 2
        cx, cy = self.position
        r = self.search_radius

        x1 = max(0, cx - r - half)
        y1 = max(0, cy - r - half)
        x2 = min(w, cx + r + half)
        y2 = min(h, cy + r + half)

        roi = gray[y1:y2, x1:x2]
        rh, rw = roi.shape[:2]
        th, tw = self.template.shape[:2]
        if rh < th or rw < tw:
            return self.position

        res = cv2.matchTemplate(roi, self.template, cv2.TM_SQDIFF_NORMED)
        min_val, _, min_loc, _ = cv2.minMaxLoc(res)
        tx, ty = min_loc

        new_x = x1 + tx + tw // 2
        new_y = y1 + ty + th // 2
        self.position = (int(new_x), int(new_y))
        return self.position
