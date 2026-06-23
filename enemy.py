import random

from tank import Tank
from settings import *

class Enemy(Tank):

    def __init__(self, x, y, color):

        super().__init__(x, y, color)

        self.speed = ENEMY_SPEED

        self.health = ENEMY_HEALTH

        self.change_direction_timer = 0

        self.shoot_timer = 0

        self.direction = random.choice(
            [
                "UP",
                "DOWN",
                "LEFT",
                "RIGHT"
            ]
        )

    def update(self):

        self.change_direction_timer += 1

        self.shoot_timer += 1

        if self.change_direction_timer >= 90:

            self.direction = random.choice(
                [
                    "UP",
                    "DOWN",
                    "LEFT",
                    "RIGHT"
                ]
            )

            self.change_direction_timer = 0

        if self.direction == "UP":
            self.y -= self.speed

        elif self.direction == "DOWN":
            self.y += self.speed

        elif self.direction == "LEFT":
            self.x -= self.speed

        elif self.direction == "RIGHT":
            self.x += self.speed

        if self.x < 0:
            self.direction = "RIGHT"

        if self.x > WIDTH - 50:
            self.direction = "LEFT"

        if self.y < 0:
            self.direction = "DOWN"

        if self.y > HEIGHT - 50:
            self.direction = "UP"

    def can_shoot(self):

        if self.shoot_timer >= 120:

            self.shoot_timer = 0

            return True

        return False