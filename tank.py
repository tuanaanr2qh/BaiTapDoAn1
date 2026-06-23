import pygame

from settings import *

class Tank:

    def __init__(self, x, y, color):

        self.x = x
        self.y = y

        self.width = 50
        self.height = 50

        self.color = color

        self.speed = PLAYER_SPEED

        self.direction = "UP"

        self.health = PLAYER_HEALTH

    def move(self, keys):

        old_x = self.x
        old_y = self.y

        if keys[pygame.K_w]:
            self.y -= self.speed
            self.direction = "UP"

        if keys[pygame.K_s]:
            self.y += self.speed
            self.direction = "DOWN"

        if keys[pygame.K_a]:
            self.x -= self.speed
            self.direction = "LEFT"

        if keys[pygame.K_d]:
            self.x += self.speed
            self.direction = "RIGHT"

        return old_x, old_y

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            self.color,
            (
                self.x,
                self.y,
                self.width,
                self.height
            )
        )

        center_x = self.x + self.width // 2
        center_y = self.y + self.height // 2

        pygame.draw.circle(
            screen,
            (50,50,50),
            (center_x, center_y),
            12
        )

        if self.direction == "UP":

            pygame.draw.line(
                screen,
                BLACK,
                (center_x, center_y),
                (center_x, center_y - 30),
                6
            )

        elif self.direction == "DOWN":

            pygame.draw.line(
                screen,
                BLACK,
                (center_x, center_y),
                (center_x, center_y + 30),
                6
            )

        elif self.direction == "LEFT":

            pygame.draw.line(
                screen,
                BLACK,
                (center_x, center_y),
                (center_x - 30, center_y),
                6
            )

        elif self.direction == "RIGHT":

            pygame.draw.line(
                screen,
                BLACK,
                (center_x, center_y),
                (center_x + 30, center_y),
                6
            )

        self.draw_health(screen)

    def draw_health(self, screen):

        pygame.draw.rect(
            screen,
            RED,
            (
                self.x,
                self.y - 10,
                50,
                5
            )
        )

        green_width = int(
            (self.health / PLAYER_HEALTH) * 50
        )

        pygame.draw.rect(
            screen,
            GREEN,
            (
                self.x,
                self.y - 10,
                green_width,
                5
            )
        )

    def damage(self, amount):

        self.health -= amount

    def is_dead(self):

        return self.health <= 0

    def get_rect(self):

        return pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )