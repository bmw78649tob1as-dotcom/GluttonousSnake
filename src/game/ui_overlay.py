import cv2


def make_start_button_rect(frame_width, frame_height):
    btn_w = int(frame_width * 0.3)
    btn_h = int(frame_height * 0.15)
    cx = frame_width // 2
    cy = frame_height // 2
    x1 = cx - btn_w // 2
    y1 = cy - btn_h // 2
    x2 = cx + btn_w // 2
    y2 = cy + btn_h // 2
    return x1, y1, x2, y2


def make_exit_zone_rect(frame_width, frame_height):
    x1 = int(frame_width * 0.7)
    x2 = frame_width - 10
    y1 = 10
    y2 = int(frame_height * 0.5)
    return x1, y1, x2, y2


def draw_start_menu(frame_bgr, btn_rect, tip, inside):
    h, w = frame_bgr.shape[:2]
    overlay = frame_bgr.copy()
    cv2.rectangle(overlay, (0, 0), (w, h), (0, 0, 0), -1)
    alpha = 0.5
    frame_bgr[:] = cv2.addWeighted(overlay, alpha, frame_bgr, 1.0 - alpha, 0)

    if btn_rect is not None:
        x1, y1, x2, y2 = btn_rect
        if inside:
            thickness = -1
            color = (60, 60, 220)
        else:
            thickness = 4
            color = (80, 80, 200)
        cv2.rectangle(frame_bgr, (x1, y1), (x2, y2), color, thickness)
        text_size, _ = cv2.getTextSize("START", cv2.FONT_HERSHEY_SIMPLEX, 1.5, 3)
        text_w, text_h = text_size
        tx = x1 + (x2 - x1 - text_w) // 2
        ty = y1 + (y2 - y1 + text_h) // 2
        cv2.putText(frame_bgr, "START", (tx, ty), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)

    if tip is not None:
        cv2.circle(frame_bgr, tip, 10, (0, 255, 255), -1)

    cv2.putText(frame_bgr, "Tap down on START to begin", (40, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

    return frame_bgr


def draw_exit_zone(frame_bgr, zone_rect, inside):
    if zone_rect is None:
        return frame_bgr
    x1, y1, x2, y2 = zone_rect
    color = (80, 80, 80)
    if inside:
        cv2.rectangle(frame_bgr, (x1, y1), (x2, y2), (0, 255, 255), 2)
    else:
        cv2.rectangle(frame_bgr, (x1, y1), (x2, y2), color, 1)
    text_size, _ = cv2.getTextSize("SHAKE HERE TO MENU", cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
    text_w, text_h = text_size
    tx = x1 + (x2 - x1 - text_w) // 2
    ty = y1 + text_h + 5
    cv2.putText(frame_bgr, "SHAKE HERE TO MENU", (tx, ty),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    return frame_bgr


def draw_prediction_arrow(frame_bgr, tip, vx, vy):
    if tip is None:
        return frame_bgr
    speed2 = vx * vx + vy * vy
    if speed2 < 4.0:
        return frame_bgr
    scale = 8.0
    x1 = int(tip[0])
    y1 = int(tip[1])
    x2 = int(tip[0] + vx * scale)
    y2 = int(tip[1] + vy * scale)
    cv2.arrowedLine(frame_bgr, (x1, y1), (x2, y2), (0, 0, 255), 2, tipLength=0.3)
    return frame_bgr
