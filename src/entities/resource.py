import pygame


class Resource:
    def __init__(self, pos, kind, amount=1):
        self.pos = pygame.Vector2(pos)
        self.kind = kind
        self.amount = amount
        self.radius = 10
        self.life = 12.0

    def update(self, dt):
        self.life -= dt

    @property
    def expired(self):
        return self.life <= 0

    def draw(self, screen, camera):
        p = camera.apply(self.pos)
        color = (245, 198, 72) if self.kind == "coins" else (150, 170, 185)
        pygame.draw.circle(screen, color, p, self.radius)
        pygame.draw.circle(screen, (35, 35, 35), p, self.radius, 2)

