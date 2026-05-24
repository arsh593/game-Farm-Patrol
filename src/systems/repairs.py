from src.core.settings import INTERACT_DISTANCE
from src.systems.collisions import nearest_damaged_fence


def update_repairs(scene, dt):
    scene.repair_target = None
    if not scene.game.input.pressed(scene.repair_key):
        return
    fence = nearest_damaged_fence(scene.player, scene.fences, INTERACT_DISTANCE)
    if not fence:
        return
    scene.repair_target = fence
    fence.repair(scene.player.repair_speed * dt)

