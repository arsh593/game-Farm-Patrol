import random

from src.data.enemies import ENEMY_TYPES
from src.entities.enemy import Enemy
from src.core.settings import SPAWN_BASE_INTERVAL


class SpawnSystem:
    def __init__(self, night):
        self.night = night
        self.timer = 0.0
        self.spawned = 0
        self.limit = 7 + night * 3
        self.interval = max(1.4, SPAWN_BASE_INTERVAL - night * 0.18)

    def update(self, dt, enemies):
        if self.spawned >= self.limit:
            return
        self.timer += dt
        active_pressure = max(0, len(enemies) - 4) * 0.35
        if self.timer < self.interval + active_pressure:
            return
        self.timer = 0.0
        self.spawned += 1
        keys = list(ENEMY_TYPES.keys())
        weights = [ENEMY_TYPES[key]["weight"] for key in keys]
        if self.night < 3:
            weights[keys.index("brute")] = 0
        enemy_type = random.choices(keys, weights=weights, k=1)[0]
        enemies.append(Enemy(enemy_type, self.night))

