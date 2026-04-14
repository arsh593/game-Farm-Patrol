import pygame

from src.core.settings import COLOR_ACCENT, COLOR_BG, COLOR_MUTED, COLOR_TEXT, WIDTH
from src.scenes.game_scene import GameScene
from src.scenes.scene import Scene
from src.ui.button import Button
from src.ui.text import draw_text


class MenuScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.buttons = [
            Button((WIDTH // 2 - 120, 330, 240, 46), "Начать ночь", self.start_game),
            Button((WIDTH // 2 - 120, 390, 240, 46), "Выход", self.game.quit),
        ]

    def start_game(self):
        self.game.scenes.set(GameScene(self.game))

    def handle_event(self, event):
        for button in self.buttons:
            button.handle_event(event)

        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.start_game()

    def draw(self, screen):
        screen.fill(COLOR_BG)
        draw_text(screen, self.game.fonts["large"], "Farm Patrol", (WIDTH // 2, 150), COLOR_ACCENT, center=True)
        draw_text(
            screen,
            self.game.fonts["normal"],
            "Ночная охрана фермы: фонарик, ловушки, ремонт и улучшения",
            (WIDTH // 2, 210),
            COLOR_TEXT,
            center=True,
        )
        draw_text(
            screen,
            self.game.fonts["small"],
            "WASD - движение   Мышь - фонарик   E - ремонт   Q - ловушка",
            (WIDTH // 2, 250),
            COLOR_MUTED,
            center=True,
        )

        for button in self.buttons:
            button.draw(screen, self.game.fonts["normal"])
