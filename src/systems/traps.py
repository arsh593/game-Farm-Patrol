from src.core.settings import TRAP_COST
from src.data.traps import TRAP_SETTINGS
from src.entities.trap import Trap


def try_place_trap(scene):
    if len(scene.traps) >= scene.player.trap_capacity:
        scene.toast = "Лимит ловушек"
        scene.toast_timer = 1.2
        return

    if scene.scraps < TRAP_COST:
        scene.toast = "Нужно 2 детали"
        scene.toast_timer = 1.2
        return

    scene.scraps -= TRAP_COST
    scene.traps.append(Trap(scene.player.pos + scene.player.facing * 34))


def update_traps(scene, dt):
    for trap in scene.traps:
        trap.update(dt)

        if not trap.active:
            continue

        for enemy in scene.enemies:
            if enemy.pos.distance_to(trap.pos) <= trap.radius + enemy.radius:
                enemy.stun(TRAP_SETTINGS["duration"])
                trap.active = False
                scene.toast = "Ловушка сработала"
                scene.toast_timer = 1.0
                break

    scene.traps = [trap for trap in scene.traps if trap.active]
