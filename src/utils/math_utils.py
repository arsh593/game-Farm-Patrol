import math
import random

import pygame


def clamp(value, low, high):
    return max(low, min(high, value))


def distance(a, b):
    return pygame.Vector2(a).distance_to(b)


def direction_to(source, target):
    vec = pygame.Vector2(target) - pygame.Vector2(source)
    if vec.length_squared() == 0:
        return pygame.Vector2()
    return vec.normalize()


def random_edge_point(width, height, margin=30):
    side = random.choice(("top", "right", "bottom", "left"))
    if side == "top":
        return pygame.Vector2(random.randint(0, width), -margin)
    if side == "right":
        return pygame.Vector2(width + margin, random.randint(0, height))
    if side == "bottom":
        return pygame.Vector2(random.randint(0, width), height + margin)
    return pygame.Vector2(-margin, random.randint(0, height))


def angle_between_degrees(a, b):
    if a.length_squared() == 0 or b.length_squared() == 0:
        return 180
    dot = clamp(a.normalize().dot(b.normalize()), -1, 1)
    return math.degrees(math.acos(dot))

