import pygame

from settings import *
from menu import Menu
from gameplay import Game

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tank Battle")


def show_option():

    volume = 70
    brightness = 80

    difficulties = [
        "EASY",
        "NORMAL",
        "HARD"
    ]

    difficulty_index = 1

    selected = 0

    font_title = pygame.font.SysFont(
        "Arial",
        60,
        bold=True
    )

    font = pygame.font.SysFont(
        "Arial",
        35
    )

    while True:

        screen.fill((40, 40, 40))

        title = font_title.render(
            "OPTION",
            True,
            YELLOW
        )

        screen.blit(
            title,
            (330, 100)
        )

        options = [

            f"Volume : {volume}%",

            f"Brightness : {brightness}%",

            f"Difficulty : {difficulties[difficulty_index]}"

        ]

        for i, text in enumerate(options):

            color = WHITE

            if i == selected:
                color = YELLOW

            render = font.render(
                text,
                True,
                color
            )

            screen.blit(
                render,
                (250, 250 + i * 80)
            )

        help_text = pygame.font.SysFont(
            "Arial",
            24
        ).render(
            "UP/DOWN Select | LEFT/RIGHT Change | ESC Back",
            True,
            WHITE
        )

        screen.blit(
            help_text,
            (150, 550)
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    return

                elif event.key == pygame.K_UP:

                    selected -= 1

                    if selected < 0:
                        selected = 2

                elif event.key == pygame.K_DOWN:

                    selected += 1

                    if selected > 2:
                        selected = 0

                elif event.key == pygame.K_LEFT:

                    if selected == 0:
                        volume = max(
                            0,
                            volume - 10
                        )

                    elif selected == 1:
                        brightness = max(
                            0,
                            brightness - 10
                        )

                    elif selected == 2:
                        difficulty_index = max(
                            0,
                            difficulty_index - 1
                        )

                elif event.key == pygame.K_RIGHT:

                    if selected == 0:
                        volume = min(
                            100,
                            volume + 10
                        )

                    elif selected == 1:
                        brightness = min(
                            100,
                            brightness + 10
                        )

                    elif selected == 2:
                        difficulty_index = min(
                            len(difficulties) - 1,
                            difficulty_index + 1
                        )


while True:

    menu = Menu(screen)

    choice = menu.run()

    if choice == "QUIT":
        break

    if choice == "OPTION":

        show_option()

        continue

    if choice == "PLAY GAME":

        game = Game(screen)

        clock = pygame.time.Clock()

        running = True

        while running:

            clock.tick(FPS)

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_SPACE:
                        game.shoot()

            game.update()

            game.draw()

            pygame.display.update()

            if game.game_over():

                waiting = True

                font = pygame.font.SysFont(
                    "Arial",
                    30
                )

                while waiting:

                    game.draw_game_over()

                    txt1 = font.render(
                        "ENTER - PLAY AGAIN",
                        True,
                        WHITE
                    )

                    txt2 = font.render(
                        "ESC - BACK TO MENU",
                        True,
                        WHITE
                    )

                    screen.blit(
                        txt1,
                        (320, 500)
                    )

                    screen.blit(
                        txt2,
                        (310, 550)
                    )

                    pygame.display.update()

                    for event in pygame.event.get():

                        if event.type == pygame.QUIT:

                            pygame.quit()
                            quit()

                        if event.type == pygame.KEYDOWN:

                            if event.key == pygame.K_RETURN:

                                game = Game(screen)

                                waiting = False

                            elif event.key == pygame.K_ESCAPE:

                                waiting = False
                                running = False

pygame.quit()