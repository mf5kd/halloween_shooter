from entity import entity
import pygame as pg

class shape_entity(entity):
    def __init__(self, screen, x: float, y: float, color: tuple, width: int, height: int) -> None:
        self.screen = screen
        self.pos: dict[str, float] = {
            'x': x,
            'y': y
        }
        self.velocity: dict[str, float] = {
            'x': 0.0,
            'y': 0.0
        }
        self.attributes: dict[str, str] = {}

        self.color: tuple = color
        self.width: int = width
        self.height: int = height

        self.image = pg.Surface((width, height))

    # This method OVERRIDES the base class's entity_make.
    def entity_make(self) -> None:
        # Instead of blitting an image, it draws a rectangle.
        pg.draw.rect(
            self.screen,
            self.color,
            (self.pos['x'], self.pos['y'], self.width, self.height)
        )   
