import pygame
from settings import *

class Menu:

    def __init__(self, screen):

        self.screen = screen

        self.title_font = pygame.font.SysFont(
            "Arial",
            80,
            bold=True
        )

        self.menu_font = pygame.font.SysFont(
            "Arial",
            45
        )

        self.small_font = pygame.font.SysFont(
            "Arial",
            24
        )

        self.selected = 0

        self.options = [
            "PLAY GAME",
            "OPTION",
            "QUIT"
        ]

    def draw_background(self):

        self.screen.fill((25, 25, 45))

        for x in range(0, WIDTH, 50):

            pygame.draw.line(
                self.screen,
                (40, 40, 70),
                (x, 0),
                (x, HEIGHT)
            )

        for y in range(0, HEIGHT, 50):

            pygame.draw.line(
                self.screen,
                (40, 40, 70),
                (0, y),
                (WIDTH, y)
            )

    def draw(self):

        self.draw_background()

        title = self.title_font.render(
            "TANK BATTLE",
            True,
            YELLOW
        )

        self.screen.blit(
            title,
            (220, 100)
        )

        for i, option in enumerate(self.options):

            color = WHITE

            if i == self.selected:
                color = YELLOW

            text = self.menu_font.render(
                option,
                True,
                color
            )

            self.screen.blit(
                text,
                (400, 320 + i * 80)
            )

    def run(self):

        clock = pygame.time.Clock()

        while True:

            clock.tick(FPS)

            self.draw()

            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    return "QUIT"

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_UP:

                        self.selected -= 1

                        if self.selected < 0:
                            self.selected = len(self.options) - 1

                    elif event.key == pygame.K_DOWN:

                        self.selected += 1

                        if self.selected >= len(self.options):
                            self.selected = 0

                    elif event.key == pygame.K_RETURN:

                        return self.options[self.selected]