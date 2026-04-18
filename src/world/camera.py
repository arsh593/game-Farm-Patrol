import pygame

from src.core.settings import HEIGHT, WIDTH, WORLD_HEIGHT, WORLD_WIDTH
from src.utils.math_utils import clamp


class Camera:
    def __init__(self):
        self.pos = pygame.Vector2(0, 0)

    def follow(self, target_pos, dt):
        desired = pygame.Vector2(target_pos.x - WIDTH / 2, target_pos.y - HEIGHT / 2)
        desired.x = clamp(desired.x, 0, WORLD_WIDTH - WIDTH)
        desired.y = clamp(desired.y, 0, WORLD_HEIGHT - HEIGHT)
        self.pos += (desired - self.pos) * min(1.0, 8.0 * dt)

    def apply(self, world_pos):
        return pygame.Vector2(world_pos) - self.pos

    def rect(self, rect):
        return pygame.Rect(rect.x - self.pos.x, rect.y - self.pos.y, rect.width, rect.height)

    def screen_to_world(self, screen_pos):
        return pygame.Vector2(screen_pos) + self.pos

