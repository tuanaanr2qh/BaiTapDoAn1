import pygame
import random

from settings import *

from tank import Tank
from bullet import Bullet
from enemy import Enemy

from scoreboard import *

from map_manager import MapManager
from explosion import Explosion


class Game:

    def __init__(self, screen):

        self.screen = screen

        self.font = pygame.font.SysFont(
            "Arial",
            28
        )

        self.big_font = pygame.font.SysFont(
            "Arial",
            70
        )

        self.player = Tank(
            100,
            100,
            GREEN
        )

        self.score = 0

        self.level = 1

        self.lives = PLAYER_LIVES

        self.high_score = load_high_score()

        self.bullets = []

        self.enemy_bullets = []

        self.enemies = []

        self.explosions = []

        self.map = MapManager()

        self.spawn_enemies()

    # ==========================
    # ENEMY
    # ==========================

    def spawn_enemies(self):

        target = self.level + 2

        while len(self.enemies) < target:

            enemy = Enemy(
                random.randint(400, 900),
                random.randint(50, 600),
                RED
            )

            self.enemies.append(enemy)

    # ==========================
    # SHOOT
    # ==========================

    def shoot(self):

        bullet = Bullet(
            self.player.x + 25,
            self.player.y + 25,
            self.player.direction
        )

        self.bullets.append(
            bullet
        )

    def enemy_shoot(self, enemy):

        bullet = Bullet(
            enemy.x + 25,
            enemy.y + 25,
            enemy.direction
        )

        self.enemy_bullets.append(
            bullet
        )

    # ==========================
    # PLAYER
    # ==========================

    def update_player(self):

        keys = pygame.key.get_pressed()

        old_x, old_y = self.player.move(keys)

        if self.player.x < 0:
            self.player.x = 0

        if self.player.y < 0:
            self.player.y = 0

        if self.player.x > WIDTH - 50:
            self.player.x = WIDTH - 50

        if self.player.y > HEIGHT - 50:
            self.player.y = HEIGHT - 50

        for wall in self.map.walls:

            if self.player.get_rect().colliderect(
                wall.get_rect()
            ):

                self.player.x = old_x
                self.player.y = old_y

    # ==========================
    # BULLET
    # ==========================

    def update_bullets(self):

        for bullet in self.bullets[:]:

            bullet.move()

            if (
                bullet.x < 0 or
                bullet.x > WIDTH or
                bullet.y < 0 or
                bullet.y > HEIGHT
            ):

                self.bullets.remove(bullet)

        for bullet in self.enemy_bullets[:]:

            bullet.move()

            if (
                bullet.x < 0 or
                bullet.x > WIDTH or
                bullet.y < 0 or
                bullet.y > HEIGHT
            ):

                self.enemy_bullets.remove(bullet)

    # ==========================
    # ENEMY UPDATE
    # ==========================

    def update_enemies(self):

        for enemy in self.enemies:

            old_x = enemy.x
            old_y = enemy.y

            enemy.update()

            for wall in self.map.walls:

                if enemy.get_rect().colliderect(
                    wall.get_rect()
                ):

                    enemy.x = old_x
                    enemy.y = old_y

                    enemy.direction = random.choice(
                        [
                            "UP",
                            "DOWN",
                            "LEFT",
                            "RIGHT"
                        ]
                    )

            if enemy.can_shoot():

                self.enemy_shoot(enemy)

    # ==========================
    # COLLISION
    # ==========================

    def bullet_enemy_collision(self):

        for bullet in self.bullets[:]:

            for enemy in self.enemies[:]:

                if enemy.get_rect().colliderect(
                    bullet.get_rect()
                ):

                    enemy.damage(25)

                    if bullet in self.bullets:
                        self.bullets.remove(bullet)

                    if enemy.is_dead():

                        self.score += 10

                        self.explosions.append(
                            Explosion(
                                enemy.x + 25,
                                enemy.y + 25
                            )
                        )

                        self.enemies.remove(enemy)

                    break

    def bullet_player_collision(self):

        for bullet in self.enemy_bullets[:]:

            if self.player.get_rect().colliderect(
                bullet.get_rect()
            ):

                self.player.damage(20)

                self.enemy_bullets.remove(
                    bullet
                )

                if self.player.is_dead():

                    self.lives -= 1

                    self.player.health = PLAYER_HEALTH

                    self.player.x = 100
                    self.player.y = 100

    def bullet_wall_collision(self):

        for bullet in self.bullets[:]:

            for wall in self.map.walls[:]:

                if wall.get_rect().colliderect(
                    bullet.get_rect()
                ):

                    wall.damage()

                    if bullet in self.bullets:
                        self.bullets.remove(
                            bullet
                        )

                    if wall.destroyed():

                        self.map.walls.remove(
                            wall
                        )

                    break

        for bullet in self.enemy_bullets[:]:

            for wall in self.map.walls[:]:

                if wall.get_rect().colliderect(
                    bullet.get_rect()
                ):

                    wall.damage()

                    if bullet in self.enemy_bullets:
                        self.enemy_bullets.remove(
                            bullet
                        )

                    if wall.destroyed():

                        self.map.walls.remove(
                            wall
                        )

                    break

    # ==========================
    # EXPLOSION
    # ==========================

    def update_explosions(self):

        for explosion in self.explosions[:]:

            explosion.update()

            if explosion.finished:

                self.explosions.remove(
                    explosion
                )

    # ==========================
    # LEVEL
    # ==========================

    def update_level(self):

        new_level = (
            self.score // LEVEL_UP_SCORE
        ) + 1

        if new_level > self.level:

            self.level = new_level

            self.spawn_enemies()

    # ==========================
    # HIGH SCORE
    # ==========================

    def update_high_score(self):

        if self.score > self.high_score:

            self.high_score = self.score

            save_high_score(
                self.high_score
            )

    # ==========================
    # UPDATE
    # ==========================

    def update(self):

        self.update_player()

        self.update_bullets()

        self.update_enemies()

        self.bullet_enemy_collision()

        self.bullet_player_collision()

        self.bullet_wall_collision()

        self.update_explosions()

        self.update_level()

        self.update_high_score()

        self.spawn_enemies()

    # ==========================
    # DRAW HUD
    # ==========================

    def draw_hud(self):

        score = self.font.render(
            f"Score: {self.score}",
            True,
            WHITE
        )

        level = self.font.render(
            f"Level: {self.level}",
            True,
            WHITE
        )

        lives = self.font.render(
            f"Lives: {self.lives}",
            True,
            WHITE
        )

        enemy_left = self.font.render(
            f"Enemies: {len(self.enemies)}",
            True,
            WHITE
        )

        high = self.font.render(
            f"High Score: {self.high_score}",
            True,
            WHITE
        )

        self.screen.blit(score, (10,10))
        self.screen.blit(level, (10,45))
        self.screen.blit(lives, (10,80))
        self.screen.blit(enemy_left, (10,115))
        self.screen.blit(high, (10,150))

    # ==========================
    # DRAW
    # ==========================

    def draw(self):

        self.screen.fill(DARK)

        self.map.draw(
            self.screen
        )

        self.player.draw(
            self.screen
        )

        for enemy in self.enemies:
            enemy.draw(
                self.screen
            )

        for bullet in self.bullets:
            bullet.draw(
                self.screen
            )

        for bullet in self.enemy_bullets:
            bullet.draw(
                self.screen
            )

        for explosion in self.explosions:
            explosion.draw(
                self.screen
            )

        self.draw_hud()

    # ==========================
    # GAME OVER
    # ==========================

    def game_over(self):

        return self.lives <= 0

    def draw_game_over(self):

        self.screen.fill(BLACK)

        title = self.big_font.render(
            "GAME OVER",
            True,
            RED
        )

        score = self.font.render(
            f"Final Score: {self.score}",
            True,
            WHITE
        )

        high = self.font.render(
            f"High Score: {self.high_score}",
            True,
            WHITE
        )

        self.screen.blit(
            title,
            (280,250)
        )

        self.screen.blit(
            score,
            (400,360)
        )

        self.screen.blit(
            high,
            (390,410)
        )
def show_game_over(self):

    while True:

        self.draw_game_over()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return "BACK"

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:
                    return "CONTINUE"

                if event.key == pygame.K_ESCAPE:
                    return "BACK"