import pygame


class InputState:
    def __init__(self):
        self.keys = pygame.key.get_pressed()
        self.mouse_pos = pygame.Vector2(0, 0)
        self.mouse_buttons = (False, False, False)
        self.just_pressed = set()

    def begin_frame(self):
        self.just_pressed.clear()
        self.keys = pygame.key.get_pressed()
        self.mouse_pos.update(pygame.mouse.get_pos())
        self.mouse_buttons = pygame.mouse.get_pressed(3)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            self.just_pressed.add(event.key)

    def pressed(self, key):
        return self.keys[key]

    def tapped(self, key):
        return key in self.just_pressed

