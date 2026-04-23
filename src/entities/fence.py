import pygame

from src.core.settings import COLOR_DANGER


class Fence:
    def __init__(self, rect, damaged=False):
        self.rect = pygame.Rect(rect)
        self.max_health = 3
        self.health = 1 if damaged else self.max_health
        self.repair_progress = 0.0

    @property
    def damaged(self):
        return self.health < self.max_health

    @property
    def broken(self):
        return self.health <= 0

    def damage(self, amount=1):
        self.health = max(0, self.health - amount)

    def repair(self, amount):
        self.repair_progress += amount
        if self.repair_progress >= 1.0:
            self.health = min(self.max_health, self.health + 1)
            self.repair_progress = 0.0

    def draw(self, screen, camera):
        rect = camera.rect(self.rect)
        if self.broken:
            color = (80, 56, 42)
        elif self.damaged:
            color = (150, 96, 54)
        else:
            color = (120, 78, 42)
        pygame.draw.rect(screen, color, rect, border_radius=3)
        pygame.draw.rect(screen, (70, 44, 28), rect, 2, border_radius=3)

        if self.broken and self.repair_progress > 0:
            bar = pygame.Rect(rect.x, rect.y - 6, rect.width * self.repair_progress, 4)
            pygame.draw.rect(screen, (92, 190, 108), bar)
        elif self.damaged:
            bar = pygame.Rect(rect.x, rect.y - 6, rect.width * (self.health / self.max_health), 4)
            pygame.draw.rect(screen, COLOR_DANGER, bar)
