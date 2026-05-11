import pygame

from src.systems.lighting import draw_lighting


def draw_game_scene(scene, screen):
    scene.tilemap.draw(screen, scene.camera)
    for crop in scene.crops:
        crop.draw(screen, scene.camera)
    for fence in scene.fences:
        fence.draw(screen, scene.camera)
    for trap in scene.traps:
        trap.draw(screen, scene.camera)
    for resource in scene.resources:
        resource.draw(screen, scene.camera)
    for enemy in scene.enemies:
        enemy.draw(screen, scene.camera)
    scene.player.draw(screen, scene.camera)
    draw_lighting(screen, scene.player, scene.camera)
    scene.hud.draw(screen, scene)
    if scene.repair_target:
        rect = scene.camera.rect(scene.repair_target.rect).inflate(12, 12)
        pygame.draw.rect(screen, (245, 220, 75), rect, 2, border_radius=5)

