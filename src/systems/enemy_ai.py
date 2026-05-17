from src.entities.resource import Resource
from src.systems.lighting import update_flashlight


def update_enemies(scene, dt):
    update_flashlight(scene.player, scene.enemies, dt)
    alive = []
    for enemy in scene.enemies:
        enemy.update(dt, scene.crops, scene.fences)
        if enemy.dead:
            if not enemy.rewarded:
                enemy.rewarded = True
                scene.repelled += 1
                scene.resources.append(Resource(enemy.pos, "coins", enemy.data["coins"]))
                if enemy.data["scraps"]:
                    scene.resources.append(Resource(enemy.pos + (12, 0), "scraps", enemy.data["scraps"]))
            continue
        alive.append(enemy)
    scene.enemies = alive
