def update_menu_click_motion(tip, btn_rect, history, max_len=6, min_down_delta=25):
    clicked = False
    if tip is not None and btn_rect is not None:
        x, y = tip
        x1, y1, x2, y2 = btn_rect
        if x1 <= x <= x2 and y1 <= y <= y2:
            history.append((x, y))
            if len(history) > max_len:
                history.pop(0)
            if len(history) >= 2:
                x0, y0 = history[0]
                dx = x - x0
                dy = y - y0
                if dy > min_down_delta and abs(dx) < min_down_delta * 0.6:
                    clicked = True
                    history.clear()
        else:
            history.clear()
    else:
        history.clear()
    return clicked, history


def update_exit_shake_gesture(tip, zone_rect, history, max_len=20, min_move=30):
    triggered = False
    if tip is not None and zone_rect is not None:
        x, y = tip
        x1, y1, x2, y2 = zone_rect
        if x1 <= x <= x2 and y1 <= y <= y2:
            history.append(x)
            if len(history) > max_len:
                history.pop(0)
            if len(history) >= 4:
                dxs = []
                for i in range(len(history) - 1):
                    dx = history[i + 1] - history[i]
                    if abs(dx) >= min_move:
                        dxs.append(dx)
                signs = []
                for dx in dxs:
                    s = 1 if dx > 0 else -1
                    if not signs or s != signs[-1]:
                        signs.append(s)
                if len(signs) >= 3:
                    triggered = True
                    history.clear()
        else:
            history.clear()
    else:
        history.clear()
    return triggered, history
