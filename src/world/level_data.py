import pygame

FIELD_RECT = pygame.Rect(330, 210, 940, 650)


def crop_positions():
    positions = []

    start_x = FIELD_RECT.x + 95
    start_y = FIELD_RECT.y + 80
    step_x = 120
    step_y = 90

    for row in range(5):
        for col in range(7):
            positions.append((start_x + col * step_x, start_y + row * step_y))

    return positions


def crop_row_y_positions():
    rows = []
    for row in range(5):
        rows.append(FIELD_RECT.y + 58 + row * 90)
    return rows


def fence_rects():
    rects = []

    left_x = 270
    right_x = 1310
    top_y = 170
    bottom_y = 890
    short_side = 22
    long_side = 64
    gap = 16

    rects.append(pygame.Rect(left_x, top_y, short_side, short_side))
    rects.append(pygame.Rect(right_x, top_y, short_side, short_side))
    rects.append(pygame.Rect(left_x, bottom_y, short_side, short_side))
    rects.append(pygame.Rect(right_x, bottom_y, short_side, short_side))

    x = left_x + short_side
    while x < right_x:
        width = min(long_side, right_x - x)
        rects.append(pygame.Rect(x, top_y, width, short_side))
        rects.append(pygame.Rect(x, bottom_y, width, short_side))
        x += long_side + gap

    y = top_y + short_side
    while y < bottom_y:
        height = min(long_side, bottom_y - y)
        rects.append(pygame.Rect(left_x, y, short_side, height))
        rects.append(pygame.Rect(right_x, y, short_side, height))
        y += long_side + gap

    return rects
