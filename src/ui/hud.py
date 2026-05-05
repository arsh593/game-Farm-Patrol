import pygame

from src.core.settings import COLOR_ACCENT, COLOR_DANGER, COLOR_GOOD, COLOR_MUTED, COLOR_PANEL, COLOR_TEXT, HEIGHT, WIDTH
from src.ui.text import draw_text


class HUD:
    def draw(self, screen, scene):
        panel = pygame.Rect(0, 0, WIDTH, 78)
        pygame.draw.rect(screen, (*COLOR_PANEL, 220), panel)

        time_left = max(0, int(scene.night_duration - scene.night_timer))
        alive = sum(1 for crop in scene.crops if crop.alive)

        draw_text(screen, scene.game.fonts["normal"], f"Ночь {scene.night}", (18, 12), COLOR_ACCENT)
        draw_text(screen, scene.game.fonts["normal"], f"До рассвета: {time_left}", (150, 12), COLOR_TEXT)
        draw_text(screen, scene.game.fonts["normal"], f"Урожай: {alive}/{len(scene.crops)}", (360, 12), COLOR_GOOD if alive else COLOR_DANGER)
        draw_text(screen, scene.game.fonts["normal"], f"Монеты: {scene.coins}", (560, 12), COLOR_ACCENT)
        draw_text(screen, scene.game.fonts["normal"], f"Детали: {scene.scraps}", (720, 12), COLOR_TEXT)
        draw_text(screen, scene.game.fonts["small"], "E ремонт   Q ловушка   Esc меню", (18, 48), COLOR_MUTED)

        if scene.toast_timer > 0:
            draw_text(screen, scene.game.fonts["normal"], scene.toast, (WIDTH // 2, HEIGHT - 38), COLOR_ACCENT, center=True)
