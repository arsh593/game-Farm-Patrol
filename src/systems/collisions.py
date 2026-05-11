import pygame


def move_player_against_fences(player, old_pos, fences):
    for fence in fences:
        if fence.broken:
            continue
        if player.rect.colliderect(fence.rect):
            player.pos.update(old_pos)
            return


def nearest_damaged_fence(player, fences, max_distance):
    candidates = []
    for fence in fences:
        if not fence.damaged:
            continue
        center = pygame.Vector2(fence.rect.center)
        distance = player.pos.distance_to(center)
        if distance <= max_distance:
            candidates.append((distance, fence))
    if not candidates:
        return None
    return min(candidates, key=lambda item: item[0])[1]

def collect_resources(player, resources):
    gained = {"coins": 0, "scraps": 0}
    remaining = []
    for resource in resources:
        if player.pos.distance_to(resource.pos) <= player.radius + resource.radius + 8:
            gained[resource.kind] += resource.amount
        else:
            remaining.append(resource)
    return gained, remaining
