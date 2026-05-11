import math

import pygame

from src.core.settings import HEIGHT, WIDTH
from src.utils.math_utils import angle_between_degrees


def enemy_in_flashlight(player, enemy):
    to_enemy = enemy.pos - player.pos
    if to_enemy.length_squared() == 0:
        return True
    if to_enemy.length() > player.flashlight_range:
        return False
    return angle_between_degrees(player.facing, to_enemy) <= player.flashlight_angle / 2


def update_flashlight(player, enemies, dt):
    for enemy in enemies:
        if enemy_in_flashlight(player, enemy):
            enemy.scare(player.flashlight_power * dt)


def draw_lighting(screen, player, camera):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((4, 8, 16, 205))

    player_screen = camera.apply(player.pos)
    pygame.draw.circle(overlay, (0, 0, 0, 0), player_screen, int(player.flashlight_range * 0.35))

    points = [player_screen]
    half = math.radians(player.flashlight_angle / 2)
    base = math.atan2(player.facing.y, player.facing.x)
    for angle in (base - half, base, base + half):
        points.append(
            (
                player_screen.x + math.cos(angle) * player.flashlight_range,
                player_screen.y + math.sin(angle) * player.flashlight_range,
            )
        )
    pygame.draw.polygon(overlay, (0, 0, 0, 0), points)
    pygame.draw.circle(overlay, (0, 0, 0, 55), player_screen, int(player.flashlight_range), 2)
    screen.blit(overlay, (0, 0))

