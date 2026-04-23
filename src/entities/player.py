import pygame

from src.core.settings import COLOR_ACCENT, COLOR_BLUE, PLAYER_START, WORLD_HEIGHT, WORLD_WIDTH
from src.utils.math_utils import clamp


class Player:
    def __init__(self, upgrades):
        self.pos = pygame.Vector2(PLAYER_START)
        self.radius = 18
        self.base_speed = 185
        self.speed = self.base_speed + upgrades["speed"] * 6
        self.flashlight_range = 205 + upgrades["flashlight_range"] * 10
        self.flashlight_angle = 48
        self.flashlight_power = 1.0 + upgrades["flashlight_power"] * 0.08
        self.repair_speed = 1.0 + upgrades["repair_speed"] * 0.07
        self.trap_capacity = 3 + upgrades["trap_capacity"] // 3
        self.facing = pygame.Vector2(1, 0)

    @property
    def rect(self):
        return pygame.Rect(self.pos.x - self.radius, self.pos.y - self.radius, self.radius * 2, self.radius * 2)

    def update(self, dt, input_state, camera):
        move = pygame.Vector2(0, 0)
        if input_state.pressed(pygame.K_w) or input_state.pressed(pygame.K_UP):
            move.y -= 1
        if input_state.pressed(pygame.K_s) or input_state.pressed(pygame.K_DOWN):
            move.y += 1
        if input_state.pressed(pygame.K_a) or input_state.pressed(pygame.K_LEFT):
            move.x -= 1
        if input_state.pressed(pygame.K_d) or input_state.pressed(pygame.K_RIGHT):
            move.x += 1
        if move.length_squared() > 0:
            move = move.normalize()
            self.pos += move * self.speed * dt
        self.pos.x = clamp(self.pos.x, self.radius, WORLD_WIDTH - self.radius)
        self.pos.y = clamp(self.pos.y, self.radius, WORLD_HEIGHT - self.radius)

        target = camera.screen_to_world(input_state.mouse_pos)
        aim = target - self.pos
        if aim.length_squared() > 0:
            self.facing = aim.normalize()

    def draw(self, screen, camera):
        p = camera.apply(self.pos)
        pygame.draw.circle(screen, (18, 24, 28), p, self.radius + 4)
        pygame.draw.circle(screen, COLOR_BLUE, p, self.radius)
        pygame.draw.circle(screen, COLOR_ACCENT, p + self.facing * 12, 5)
