class SceneManager:
    def __init__(self):
        self.current = None

    def set(self, scene):
        self.current = scene

    def handle_event(self, event):
        if self.current:
            self.current.handle_event(event)

    def update(self, dt):
        if self.current:
            self.current.update(dt)

    def draw(self, screen):
        if self.current:
            self.current.draw(screen)

