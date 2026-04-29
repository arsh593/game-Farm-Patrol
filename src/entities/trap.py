import pygame

from src.core.settings import COLOR_ACCENT
from src.data.traps import TRAP_SETTINGS


class Trap:
    def __init__(self, pos):
        self.pos = pygame.Vector2(pos)
        self.radius = TRAP_SETTINGS["radius"]
        self.active = True
        self.life = 14.0

    def update(self, dt):
        self.life -= dt
        if self.life <= 0:
            self.active = False

    def draw(self, screen, camera):
        p = camera.apply(self.pos)
        color = COLOR_ACCENT if self.active else (85, 85, 75)
        pygame.draw.circle(screen, color, p, self.radius, 3)
        pygame.draw.line(screen, color, (p.x - 10, p.y), (p.x + 10, p.y), 2)
        pygame.draw.line(screen, color, (p.x, p.y - 10), (p.x, p.y + 10), 2)

