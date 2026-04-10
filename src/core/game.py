import pygame

from src.core.input import InputState
from src.core.settings import FPS, HEIGHT, TITLE, WIDTH
from src.scenes.menu_scene import MenuScene
from src.scenes.scene_manager import SceneManager


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(TITLE)
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.input = InputState()
        self.running = True
        self.fonts = {
            "small": pygame.font.SysFont("arial", 18),
            "normal": pygame.font.SysFont("arial", 24),
            "large": pygame.font.SysFont("arial", 42, bold=True),
        }
        self.progress = {
            "night": 1,
            "coins": 0,
            "scraps": 0,
            "upgrades": {
                "speed": 0,
                "flashlight_range": 0,
                "flashlight_power": 0,
                "repair_speed": 0,
                "trap_capacity": 0,
            },
            "last_result": None,
        }
        self.scenes = SceneManager()
        self.scenes.set(MenuScene(self))

    def quit(self):
        self.running = False

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            dt = min(dt, 0.05)
            self.input.begin_frame()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()
                self.input.handle_event(event)
                self.scenes.handle_event(event)

            self.scenes.update(dt)
            self.scenes.draw(self.screen)
            pygame.display.flip()

        pygame.quit()

