from src.core.settings import COLOR_TEXT


def draw_text(screen, font, text, pos, color=COLOR_TEXT, center=False):
    surface = font.render(str(text), True, color)
    rect = surface.get_rect()
    if center:
        rect.center = pos
    else:
        rect.topleft = pos
    screen.blit(surface, rect)
    return rect

