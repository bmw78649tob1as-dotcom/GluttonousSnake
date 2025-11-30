# src/game/snake_game.py

import math
import random

import cv2
import cvzone

from src import config


class SnakeGame:


    def __init__(self):

        self.points = []
        self.lengths = []
        self.current_length = 0
        self.allowed_length = config.INITIAL_ALLOWED_LENGTH
        self.previous_head = (0, 0)


        self.img_food = cv2.imread(config.FOOD_IMAGE_PATH, cv2.IMREAD_UNCHANGED)
        if self.img_food is None:
            raise FileNotFoundError(f"can not find picture of food: {config.FOOD_IMAGE_PATH}")
        self.h_food, self.w_food, _ = self.img_food.shape


        self.food_point = (0, 0)
        self.random_food_location()

        self.score = 0
        self.game_over = False

    def random_food_location(self):
        self.food_point = (
            random.randint(200, config.WINDOW_WIDTH - 200),
            random.randint(200, config.WINDOW_HEIGHT - 200),
        )

    def update(self, img_main, current_head):

        px, py = self.previous_head
        cx, cy = current_head


        if px == 0 and py == 0 and not self.points:
            px, py = cx, cy
            self.previous_head = (cx, cy)

        self.points.append([cx, cy])
        distance = math.hypot(cx - px, cy - py)
        self.lengths.append(distance)
        self.current_length += distance
        self.previous_head = (cx, cy)

        if self.current_length > self.allowed_length:

            for i, length in enumerate(self.lengths):
                self.current_length -= length
                self.lengths.pop(i)
                self.points.pop(i)
                if self.current_length <= self.allowed_length:
                    break

        fx, fy = self.food_point
        if (fx - self.w_food // 2 < cx < fx + self.w_food // 2 and
                fy - self.h_food // 2 < cy < fy + self.h_food // 2):

            self.random_food_location()
            self.allowed_length += config.GROW_PER_FOOD
            self.score += 1
            print("Score:", self.score)

        if self.points:
            for i in range(1, len(self.points)):
                pt1 = tuple(map(int, self.points[i - 1]))
                pt2 = tuple(map(int, self.points[i]))
                cv2.line(img_main, pt1, pt2, (0, 0, 255), 20)

            head_point = tuple(map(int, self.points[-1]))
            cv2.circle(img_main, head_point, 20, (200, 0, 200), cv2.FILLED)

        img_main = cvzone.overlayPNG(
            img_main,
            self.img_food,
            (fx - self.w_food // 2, fy - self.h_food // 2)
        )

        cvzone.putTextRect(
            img_main,
            f'Score: {self.score}',
            [50, 80],
            scale=3,
            thickness=5,
            offset=10
        )


        return img_main