class Timer:
    def __init__(self, duration):
        self.duration = duration
        self.time = 0.0

    def update(self, dt):
        self.time += dt

    def ready(self):
        return self.time >= self.duration

    def reset(self):
        self.time = 0.0

    def progress(self):
        if self.duration <= 0:
            return 1.0
        return min(1.0, self.time / self.duration)

