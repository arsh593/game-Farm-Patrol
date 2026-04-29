import random

import pygame

from src.core.settings import WORLD_HEIGHT, WORLD_WIDTH
from src.data.enemies import ENEMY_TYPES
from src.utils.math_utils import direction_to, random_edge_point

FENCE_BREAK_HIT_TIME = 0.75
GATE_PASS_DISTANCE = 115
GATE_REACHED_DISTANCE = 45


class Enemy:
    # Состояния врага. Это просто слова, чтобы понимать, что он сейчас делает.
    SEEK_CROP = "seek_crop"
    BREAKING_FENCE = "breaking_fence"
    STEALING = "stealing"
    FLEEING = "fleeing"
    STUNNED = "stunned"
    ESCAPED = "escaped"

    def __init__(self, enemy_type, night):
        self.enemy_type = enemy_type
        self.data = ENEMY_TYPES[enemy_type]
        self.pos = random_edge_point(WORLD_WIDTH, WORLD_HEIGHT)
        self.radius = 15 if enemy_type != "brute" else 20
        self.speed = self.data["speed"] + min(38, night * 3)
        self.state = self.SEEK_CROP

        self.target = None
        self.fence_target = None
        self.path_fence = None
        self.path_inside_point = None
        self.path_step = "none"

        self.fear = 0.0
        self.steal_timer = 0.0
        self.break_timer = 0.0
        self.stun_timer = 0.0

        self.rewarded = False
        self.dead = False

    @property
    def rect(self):
        return pygame.Rect(self.pos.x - self.radius, self.pos.y - self.radius, self.radius * 2, self.radius * 2)

    def choose_target(self, crops):
        alive_crops = []

        for crop in crops:
            if crop.alive:
                alive_crops.append(crop)

        if len(alive_crops) == 0:
            self.target = None
            return

        self.target = min(alive_crops, key=lambda crop: self.pos.distance_squared_to(crop.pos))

    def update(self, dt, crops, fences):
        # Враг каждый кадр смотрит на свое состояние.
        # Если он оглушен - ждет. Если ломает забор - ломает.
        # Если ничего не мешает - идет к грядке.
        if self.state == self.STUNNED:
            self.update_stunned(dt)
            return

        if self.state == self.FLEEING:
            self.run_away(dt)
            return

        if self.state == self.BREAKING_FENCE:
            self.break_fence(dt)
            return

        if not self.target or not self.target.alive:
            self.choose_target(crops)

        if not self.target:
            self.state = self.FLEEING
            return

        if self.state == self.SEEK_CROP:
            self.go_to_crop(dt, fences)
        elif self.state == self.STEALING:
            self.steal_crop(dt)

    def update_stunned(self, dt):
        self.stun_timer -= dt
        if self.stun_timer <= 0:
            self.state = self.FLEEING

    def run_away(self, dt):
        center = pygame.Vector2(WORLD_WIDTH / 2, WORLD_HEIGHT / 2)
        away = direction_to(center, self.pos)

        if away.length_squared() == 0:
            away = pygame.Vector2(random.uniform(-1, 1), random.uniform(-1, 1)).normalize()

        self.pos += away * self.speed * 1.25 * dt

        if self.pos.x < -60 or self.pos.x > WORLD_WIDTH + 60 or self.pos.y < -60 or self.pos.y > WORLD_HEIGHT + 60:
            self.state = self.ESCAPED
            self.dead = True

    def go_to_crop(self, dt, fences):
        destination = self.choose_destination(fences)

        old_pos = self.pos.copy()
        self.pos += direction_to(self.pos, destination) * self.speed * dt

        # Если враг уперся в забор, то он не проходит сквозь него.
        # Он возвращается назад и начинает ломать этот кусок забора.
        fence = self.get_touched_fence(fences)
        if fence and not self.is_passing_broken_gate():
            self.pos.update(old_pos)
            self.fence_target = fence
            self.break_timer = 0.0
            self.state = self.BREAKING_FENCE
            return

        if self.rect.colliderect(self.target.rect):
            self.state = self.STEALING
            self.steal_timer = 0.0

    def choose_destination(self, fences):
        if self.path_fence and self.path_fence.broken:
            return self.follow_broken_fence_path()

        # Тут враг решает, что быстрее:
        # 1. идти прямо к грядке и ломать забор, если он мешает;
        # 2. сделать крюк к уже сломанному забору и пройти через него.
        direct_fence = self.first_fence_between(self.pos, self.target.pos, fences)
        direct_time = self.pos.distance_to(self.target.pos) / self.speed

        if direct_fence:
            direct_time += direct_fence.health * FENCE_BREAK_HIT_TIME

        broken_fence = self.best_broken_fence(fences)

        if not broken_fence:
            self.path_fence = None
            self.path_inside_point = None
            self.path_step = "none"
            return self.target.pos

        hole_pos = pygame.Vector2(broken_fence.rect.center)
        hole_time = self.pos.distance_to(hole_pos) / self.speed
        hole_time += hole_pos.distance_to(self.target.pos) / self.speed

        if hole_time + 0.25 < direct_time:
            self.path_fence = broken_fence
            self.path_inside_point = None
            self.path_step = "to_hole"
            return self.follow_broken_fence_path()

        self.path_fence = None
        self.path_inside_point = None
        self.path_step = "none"
        return self.target.pos

    def follow_broken_fence_path(self):
        # Чтобы враг не застревал прямо в дырке забора, он идет не в одну точку,
        # а в две: сначала к сломанному забору, потом чуть внутрь огорода.
        hole_pos = pygame.Vector2(self.path_fence.rect.center)

        if self.path_step == "to_hole" and self.pos.distance_to(hole_pos) > GATE_REACHED_DISTANCE:
            return hole_pos

        self.path_step = "inside"

        if not self.path_inside_point:
            inside_direction = self.get_gate_inside_direction(self.path_fence)
            self.path_inside_point = hole_pos + inside_direction * GATE_PASS_DISTANCE

        if self.pos.distance_to(self.path_inside_point) > GATE_REACHED_DISTANCE:
            return self.path_inside_point

        self.path_fence = None
        self.path_inside_point = None
        self.path_step = "none"
        return self.target.pos

    def get_gate_inside_direction(self, fence):
        # Для прохода через забор враг должен идти не по диагонали,
        # а прямо внутрь фермы. Так он не цепляет соседние куски забора.
        center = pygame.Vector2(fence.rect.center)

        if fence.rect.height > fence.rect.width:
            if center.x < WORLD_WIDTH / 2:
                return pygame.Vector2(1, 0)
            return pygame.Vector2(-1, 0)

        if center.y < WORLD_HEIGHT / 2:
            return pygame.Vector2(0, 1)
        return pygame.Vector2(0, -1)

    def is_passing_broken_gate(self):
        if not self.path_fence or not self.path_fence.broken:
            return False

        hole_pos = pygame.Vector2(self.path_fence.rect.center)
        return self.pos.distance_to(hole_pos) < GATE_PASS_DISTANCE

    def best_broken_fence(self, fences):
        broken_fences = []

        for fence in fences:
            if fence.broken:
                broken_fences.append(fence)

        if len(broken_fences) == 0:
            return None

        return min(
            broken_fences,
            key=lambda fence: self.pos.distance_to(pygame.Vector2(fence.rect.center))
            + pygame.Vector2(fence.rect.center).distance_to(self.target.pos),
        )

    def first_fence_between(self, start, end, fences):
        # Это не настоящий A*. Тут просто проверяется линия до цели.
        # Если по этой линии стоит целый забор, значит врагу придется его ломать.
        direction = end - start

        if direction.length_squared() == 0:
            return None

        distance = direction.length()
        direction = direction.normalize()
        step = 12
        checked = 0

        while checked < distance:
            point = start + direction * checked
            test_rect = pygame.Rect(point.x - self.radius, point.y - self.radius, self.radius * 2, self.radius * 2)

            for fence in fences:
                if fence.broken:
                    continue

                if test_rect.colliderect(fence.rect):
                    return fence

            checked += step

        return None

    def get_touched_fence(self, fences):
        for fence in fences:
            if fence.broken:
                continue

            if self.rect.colliderect(fence.rect):
                return fence

        return None

    def break_fence(self, dt):
        if not self.fence_target or self.fence_target.broken:
            self.state = self.SEEK_CROP
            return

        # Каждые 0.75 секунды враг снимает 1 здоровье у забора.
        self.break_timer += dt

        if self.break_timer >= FENCE_BREAK_HIT_TIME:
            self.fence_target.damage(1)
            self.break_timer = 0.0

            if self.fence_target.broken:
                self.state = self.SEEK_CROP

    def steal_crop(self, dt):
        self.steal_timer += dt

        if self.steal_timer >= 1.0:
            self.target.damage(self.data["steal_power"])
            self.steal_timer = 0.0

            if not self.target.alive:
                self.state = self.FLEEING

    def scare(self, amount):
        if self.state in (self.STEALING, self.SEEK_CROP, self.BREAKING_FENCE):
            self.fear += amount

            if self.fear >= self.data["fear_limit"]:
                self.state = self.FLEEING

    def stun(self, duration):
        if self.state not in (self.FLEEING, self.ESCAPED):
            self.state = self.STUNNED
            self.stun_timer = duration

    def draw(self, screen, camera):
        p = camera.apply(self.pos)
        pygame.draw.circle(screen, (19, 18, 17), p, self.radius + 3)
        pygame.draw.circle(screen, self.data["color"], p, self.radius)

        if self.state == self.STUNNED:
            pygame.draw.circle(screen, (245, 220, 75), p, self.radius + 7, 2)
        elif self.state == self.FLEEING:
            pygame.draw.circle(screen, (120, 185, 255), p, self.radius + 5, 2)
        elif self.state == self.BREAKING_FENCE:
            pygame.draw.circle(screen, (230, 90, 70), p, self.radius + 6, 2)

        if self.fear > 0 and self.state != self.FLEEING:
            width = int((self.fear / self.data["fear_limit"]) * self.radius * 2)
            pygame.draw.rect(screen, (245, 220, 75), (p.x - self.radius, p.y - self.radius - 10, width, 4))
