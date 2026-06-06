class SpatialGrid:
    def __init__(self, cell_size=96):
        self.cell_size = cell_size
        self.cells = {}

    def _key(self, pos):
        return int(pos.x // self.cell_size), int(pos.y // self.cell_size)

    def clear(self):
        self.cells.clear()

    def insert(self, entity):
        self.cells.setdefault(self._key(entity.pos), []).append(entity)

    def nearby(self, pos):
        cx, cy = self._key(pos)
        result = []
        for y in range(cy - 1, cy + 2):
            for x in range(cx - 1, cx + 2):
                result.extend(self.cells.get((x, y), []))
        return result

