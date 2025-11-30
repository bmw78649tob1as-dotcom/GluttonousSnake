import cv2

from src import config
from src.game.snake_game import SnakeGame
from src.vision.camera import Camera
from src.vision.hand_segment import segment_hand
from src.vision.fingertip_detector import detect_fingertip
from src.vision.fingertip_tracker import FingertipTracker
from src.vision.smooth import PositionSmoother
from src.game.ui_overlay import (
    make_start_button_rect,
    make_exit_zone_rect,
    draw_start_menu,
    draw_exit_zone,
    draw_prediction_arrow,
)
from src.game.gestures import (
    update_menu_click_motion,
    update_exit_shake_gesture,
)


STATE_MENU = "MENU"
STATE_PLAYING = "PLAYING"


def main():
    game = SnakeGame()
    camera = Camera(0)
    tracker = FingertipTracker()
    smoother = PositionSmoother(alpha=0.4)

    first_frame = camera.read()
    if first_frame is None:
        camera.release()
        return

    frame_height, frame_width = first_frame.shape[:2]
    start_button_rect = make_start_button_rect(frame_width, frame_height)
    exit_zone_rect = make_exit_zone_rect(frame_width, frame_height)

    state = STATE_MENU
    start_click_history = []
    exit_shake_history = []
    last_tip = None
    vel_x = 0.0
    vel_y = 0.0

    while True:
        frame = camera.read()
        if frame is None:
            break

        hand_mask, hand_center = segment_hand(frame)
        detection = detect_fingertip(hand_mask, hand_center)

        if detection is not None:
            tracker.update_template(frame, detection)

        tracked = tracker.track(frame)

        tip = None
        if tracked is not None:
            tip = tracked
        elif detection is not None:
            tip = detection

        tip = smoother.update(tip)

        if tip is not None and last_tip is not None:
            raw_vx = tip[0] - last_tip[0]
            raw_vy = tip[1] - last_tip[1]
            vel_x = 0.7 * vel_x + 0.3 * raw_vx
            vel_y = 0.7 * vel_y + 0.3 * raw_vy
        else:
            vel_x *= 0.5
            vel_y *= 0.5

        last_tip = tip

        if state == STATE_MENU:
            display = frame.copy()

            inside = False
            if tip is not None and start_button_rect is not None:
                x, y = tip
                x1, y1, x2, y2 = start_button_rect
                if x1 <= x <= x2 and y1 <= y <= y2:
                    inside = True

            clicked, start_click_history = update_menu_click_motion(
                tip, start_button_rect, start_click_history
            )

            display = draw_start_menu(display, start_button_rect, tip, inside)

            cv2.imshow("Snake Game - Phase 2", display)
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break

            if clicked:
                game = SnakeGame()
                exit_shake_history = []
                state = STATE_PLAYING
            continue

        display = frame.copy()

        if hand_mask is not None:
            mask_color = cv2.cvtColor(hand_mask, cv2.COLOR_GRAY2BGR)
            display = cv2.addWeighted(display, 0.7, mask_color, 0.3, 0)

        if tip is not None:
            cv2.circle(display, tip, 8, (0, 255, 0), cv2.FILLED)
            display = game.update(display, tip)
        else:
            fallback = (config.WINDOW_WIDTH // 2, config.WINDOW_HEIGHT // 2)
            display = game.update(display, fallback)

        inside_exit = False
        if tip is not None and exit_zone_rect is not None:
            x, y = tip
            x1, y1, x2, y2 = exit_zone_rect
            if x1 <= x <= x2 and y1 <= y <= y2:
                inside_exit = True

        triggered, exit_shake_history = update_exit_shake_gesture(
            tip, exit_zone_rect, exit_shake_history
        )

        display = draw_exit_zone(display, exit_zone_rect, inside_exit)
        display = draw_prediction_arrow(display, tip, vel_x, vel_y)

        if triggered:
            game = SnakeGame()
            state = STATE_MENU
            start_click_history = []
            exit_shake_history = []

        cv2.imshow("Snake Game - Phase 2", display)
        if hand_mask is not None:
            cv2.imshow("Hand Mask", hand_mask)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()