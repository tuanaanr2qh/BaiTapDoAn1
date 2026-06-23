import pygame

class Bullet:

    def __init__(self, x, y, direction):

        self.x = x
        self.y = y

        self.direction = direction

        self.speed = 10

        self.radius = 5

    def move(self):

        if self.direction == "UP":
            self.y -= self.speed

        elif self.direction == "DOWN":
            self.y += self.speed

        elif self.direction == "LEFT":
            self.x -= self.speed

        elif self.direction == "RIGHT":
            self.x += self.speed

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            (255,255,0),
            (int(self.x), int(self.y)),
            self.radius
        )

    def get_rect(self):

        return pygame.Rect(
            self.x - 5,
            self.y - 5,
            10,
            10
        )