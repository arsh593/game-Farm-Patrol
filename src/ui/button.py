import pygame

from src.core.settings import COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_LIGHT, COLOR_TEXT
from src.ui.text import draw_text


class Button:
    def __init__(self, rect, label, action):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.action = action

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.action()

    def draw(self, screen, font):
        hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(screen, COLOR_PANEL_LIGHT if hovered else COLOR_PANEL, self.rect, border_radius=6)
        pygame.draw.rect(screen, COLOR_ACCENT if hovered else (84, 93, 82), self.rect, 2, border_radius=6)
        draw_text(screen, font, self.label, self.rect.center, COLOR_TEXT, center=True)

