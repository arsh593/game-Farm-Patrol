import random

import pygame

from src.core.events import EventBus
from src.core.settings import COLOR_BG, NIGHT_BASE_DURATION
from src.entities.crop import Crop
from src.entities.fence import Fence
from src.entities.player import Player
from src.entities.resource import Resource
from src.scenes.scene import Scene
from src.systems.collisions import collect_resources, move_player_against_fences
from src.systems.enemy_ai import update_enemies
from src.systems.render_system import draw_game_scene
from src.systems.repairs import update_repairs
from src.systems.spawning import SpawnSystem
from src.systems.traps import try_place_trap, update_traps
from src.ui.hud import HUD
from src.world.camera import Camera
from src.world.level_data import crop_positions, fence_rects
from src.world.tilemap import TileMap


class GameScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.events = EventBus()
        self.night = game.progress["night"]
        self.night_duration = max(50.0, NIGHT_BASE_DURATION + min(15, self.night * 2))
        self.night_timer = 0.0
        self.player = Player(game.progress["upgrades"])
        self.camera = Camera()
        self.tilemap = TileMap()
        self.hud = HUD()
        self.crops = [Crop(x, y) for x, y in crop_positions()]
        self.fences = [Fence(rect, damaged=random.random() < 0.18) for rect in fence_rects()]
        self.enemies = []
        self.traps = []
        self.resources = self.make_start_scraps()
        self.spawn_system = SpawnSystem(self.night)
        self.repelled = 0
        self.coins = 0
        self.scraps = 1
        self.toast = ""
        self.toast_timer = 0.0
        self.repair_target = None
        self.repair_key = pygame.K_e

    def make_start_scraps(self):
        # Это детали, которые просто лежат на ферме.
        # Игрок подходит к ним и автоматически собирает.
        places = [
            (420, 250),
            (1190, 260),
            (420, 820),
            (1180, 820),
            (780, 210),
            (800, 910),
        ]
        scraps = []

        for place in places:
            scraps.append(Resource(place, "scraps", 1))

        return scraps

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE:
            from src.scenes.menu_scene import MenuScene
            self.game.scenes.set(MenuScene(self.game))
        elif event.key == pygame.K_q:
            try_place_trap(self)

    def update(self, dt):
        # Тут главный порядок игры:
        # игрок двигается, враги думают, ловушки работают, ресурсы собираются.
        self.night_timer += dt
        self.toast_timer = max(0.0, self.toast_timer - dt)
        old_pos = self.player.pos.copy()
        self.player.update(dt, self.game.input, self.camera)
        move_player_against_fences(self.player, old_pos, self.fences)
        self.camera.follow(self.player.pos, dt)

        self.spawn_system.update(dt, self.enemies)
        update_repairs(self, dt)
        update_traps(self, dt)
        update_enemies(self, dt)

        for resource in self.resources:
            resource.update(dt)
        self.resources = [resource for resource in self.resources if not resource.expired]
        gained, self.resources = collect_resources(self.player, self.resources)
        self.coins += gained["coins"]
        self.scraps += gained["scraps"]

        if self.is_finished():
            self.finish()

    def is_finished(self):
        crops_alive = any(crop.alive for crop in self.crops)
        dawn = self.night_timer >= self.night_duration
        lost = not crops_alive
        return dawn or lost

    def finish(self):
        crops_alive = sum(1 for crop in self.crops if crop.alive)
        survived = crops_alive > 0
        bonus = crops_alive // 2
        if survived:
            bonus += self.night * 2
        result = {
            "night": self.night,
            "survived": survived,
            "crops_alive": crops_alive,
            "crops_total": len(self.crops),
            "repelled": self.repelled,
            "coins": self.coins + bonus,
            "scraps": self.scraps,
        }
        from src.scenes.result_scene import ResultScene
        self.game.scenes.set(ResultScene(self.game, result))

    def draw(self, screen):
        screen.fill(COLOR_BG)
        draw_game_scene(self, screen)
