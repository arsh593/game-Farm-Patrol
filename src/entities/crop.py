import pygame

from src.core.settings import COLOR_DANGER, COLOR_GOOD


class Crop:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.max_health = 3
        self.health = self.max_health
        self.rect = pygame.Rect(x - 28, y - 22, 56, 44)

    @property
    def alive(self):
        return self.health > 0

    def damage(self, amount):
        self.health = max(0, self.health - amount)

    def draw(self, screen, camera):
        rect = camera.rect(self.rect)
        color = COLOR_GOOD if self.alive else COLOR_DANGER
        pygame.draw.rect(screen, (57, 42, 29), rect.inflate(8, 8), border_radius=5)
        pygame.draw.rect(screen, color, rect, border_radius=5)
        for i in range(self.health):
            pygame.draw.circle(screen, (232, 226, 92), (rect.x + 14 + i * 14, rect.y + 20), 5)

