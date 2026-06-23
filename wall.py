import pygame

from settings import *

class Wall:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.width = 50
        self.height = 50

        self.health = WALL_HEALTH

    def draw(self, screen):

        color = GRAY

        if self.health == 2:
            color = (140,140,140)

        elif self.health == 1:
            color = (180,180,180)

        pygame.draw.rect(
            screen,
            color,
            (
                self.x,
                self.y,
                self.width,
                self.height
            )
        )

    def damage(self):

        self.health -= 1

    def destroyed(self):

        return self.health <= 0

    def get_rect(self):

        return pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )