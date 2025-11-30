import cv2
import numpy as np

YCRCB_LOWER_A = np.array([0,   133, 77], dtype=np.uint8)
YCRCB_UPPER_A = np.array([255, 173, 127], dtype=np.uint8)

YCRCB_LOWER_B = np.array([0,   130, 70], dtype=np.uint8)
YCRCB_UPPER_B = np.array([255, 180, 135], dtype=np.uint8)


from src import config


def color_threshold(frame_bgr):
    img_ycrcb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2YCrCb)

    if getattr(config, "SKIN_PRESET", "A") == "B":
        lower = YCRCB_LOWER_B
        upper = YCRCB_UPPER_B
    else:
        lower = YCRCB_LOWER_A
        upper = YCRCB_UPPER_A

    mask = cv2.inRange(img_ycrcb, lower, upper)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)
    return mask
