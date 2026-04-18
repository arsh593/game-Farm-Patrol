import pygame

from src.core.settings import COLOR_DIRT, COLOR_DIRT_DARK, COLOR_GRASS, COLOR_GRASS_DARK, WORLD_HEIGHT, WORLD_WIDTH
from src.world.level_data import FIELD_RECT, crop_row_y_positions


class TileMap:
    def __init__(self, tile_size=64):
        self.tile_size = tile_size

    def draw(self, screen, camera):
        start_x = int(camera.pos.x // self.tile_size) * self.tile_size
        start_y = int(camera.pos.y // self.tile_size) * self.tile_size
        end_x = int(camera.pos.x + screen.get_width() + self.tile_size)
        end_y = int(camera.pos.y + screen.get_height() + self.tile_size)

        for y in range(start_y, min(WORLD_HEIGHT, end_y), self.tile_size):
            for x in range(start_x, min(WORLD_WIDTH, end_x), self.tile_size):
                rect = pygame.Rect(x - camera.pos.x, y - camera.pos.y, self.tile_size, self.tile_size)
                color = COLOR_GRASS if (x // self.tile_size + y // self.tile_size) % 2 == 0 else COLOR_GRASS_DARK
                pygame.draw.rect(screen, color, rect)

        dirt = pygame.Rect(FIELD_RECT.x - camera.pos.x, FIELD_RECT.y - camera.pos.y, FIELD_RECT.width, FIELD_RECT.height)
        pygame.draw.rect(screen, COLOR_DIRT, dirt, border_radius=14)
        for y in crop_row_y_positions():
            row = pygame.Rect(FIELD_RECT.x + 55 - camera.pos.x, y - camera.pos.y, FIELD_RECT.width - 110, 48)
            pygame.draw.rect(screen, COLOR_DIRT_DARK, row, border_radius=8)
