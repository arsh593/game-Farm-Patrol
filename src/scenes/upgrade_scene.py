import pygame

from src.core.settings import COLOR_ACCENT, COLOR_BG, COLOR_GOOD, COLOR_MUTED, COLOR_TEXT, WIDTH
from src.data.upgrades import UPGRADES
from src.scenes.game_scene import GameScene
from src.scenes.scene import Scene
from src.ui.text import draw_text


class UpgradeScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.message = ""

    def buy(self, key):
        upgrade = UPGRADES[key]
        level = self.game.progress["upgrades"][key]

        if level >= upgrade["max_level"]:
            self.message = "Уже максимум"
            return

        cost = upgrade["cost"] * (level + 1)
        currency = upgrade["currency"]

        if self.game.progress[currency] < cost:
            self.message = "Не хватает ресурсов"
            return

        self.game.progress[currency] -= cost
        self.game.progress["upgrades"][key] += 1
        self.message = f"Куплено: {upgrade['name']}"

    def next_night(self):
        self.game.progress["night"] += 1
        self.game.scenes.set(GameScene(self.game))

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return

        keys = list(UPGRADES.keys())
        if pygame.K_1 <= event.key <= pygame.K_5:
            index = event.key - pygame.K_1
            if index < len(keys):
                self.buy(keys[index])
        elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
            self.next_night()

    def draw(self, screen):
        screen.fill(COLOR_BG)
        draw_text(screen, self.game.fonts["large"], "Улучшения", (WIDTH // 2, 70), COLOR_ACCENT, center=True)
        draw_text(
            screen,
            self.game.fonts["normal"],
            f"Монеты: {self.game.progress['coins']}   Детали: {self.game.progress['scraps']}",
            (WIDTH // 2, 125),
            COLOR_TEXT,
            center=True,
        )

        for i, (key, upgrade) in enumerate(UPGRADES.items(), start=1):
            level = self.game.progress["upgrades"][key]
            maxed = level >= upgrade["max_level"]
            cost = upgrade["cost"] * (level + 1)
            currency = "монет" if upgrade["currency"] == "coins" else "деталей"
            status = "максимум" if maxed else f"{cost} {currency}"
            line = f"{i}. {upgrade['name']}  ур. {level}/{upgrade['max_level']}  цена: {status}"
            draw_text(screen, self.game.fonts["normal"], line, (150, 180 + (i - 1) * 55), COLOR_TEXT)
            draw_text(screen, self.game.fonts["small"], upgrade["description"], (174, 210 + (i - 1) * 55), COLOR_MUTED)

        if self.message:
            draw_text(screen, self.game.fonts["normal"], self.message, (WIDTH // 2, 500), COLOR_GOOD, center=True)

        draw_text(screen, self.game.fonts["small"], "1-5 - купить   Enter/Space - следующая ночь", (WIDTH // 2, 590), COLOR_MUTED, center=True)
