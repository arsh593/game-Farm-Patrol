import pygame

from src.core.settings import COLOR_BG, COLOR_GOOD, COLOR_MUTED, COLOR_TEXT, WIDTH
from src.scenes.scene import Scene
from src.scenes.upgrade_scene import UpgradeScene
from src.ui.text import draw_text


class ResultScene(Scene):
    def __init__(self, game, result):
        super().__init__(game)
        self.result = result
        self.game.progress["last_result"] = result
        self.game.progress["coins"] += result["coins"]
        self.game.progress["scraps"] += result["scraps"]

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_SPACE):
            self.game.scenes.set(UpgradeScene(self.game))

    def draw(self, screen):
        screen.fill(COLOR_BG)

        title = "Рассвет наступил" if self.result["survived"] else "Ферма разграблена"
        color = COLOR_GOOD if self.result["survived"] else (220, 95, 85)
        draw_text(screen, self.game.fonts["large"], title, (WIDTH // 2, 115), color, center=True)

        lines = [
            f"Ночь: {self.result['night']}",
            f"Сохранено грядок: {self.result['crops_alive']} из {self.result['crops_total']}",
            f"Отпугнуто врагов: {self.result['repelled']}",
            f"Заработано монет: {self.result['coins']}",
            f"Найдено деталей: {self.result['scraps']}",
            f"Всего монет: {self.game.progress['coins']}   Детали: {self.game.progress['scraps']}",
        ]

        for i, line in enumerate(lines):
            draw_text(screen, self.game.fonts["normal"], line, (WIDTH // 2, 205 + i * 36), COLOR_TEXT, center=True)

        draw_text(screen, self.game.fonts["small"], "Enter/Space - перейти к улучшениям", (WIDTH // 2, 520), COLOR_MUTED, center=True)
