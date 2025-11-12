from __future__ import annotations
import pygame as pg
import math 

class entity:
    def __init__(self, image: str, screen, x: float, y: float) -> None:
        self.image: pg.Surface = pg.image.load(f"assets/{image}")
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

    def entity_make(self) -> None: 
         self.screen.blit(self.image, (self.pos['x'], self.pos['y']))

    def is_collision(self, other: entity) -> bool:
        self_width, self_height = self.image.get_size()
        other_width, other_height = other.image.get_size()

        x1: float = self.pos['x'] + self_width / 2
        x2: float = other.pos['x'] + other_width / 2
        y1: float = self.pos['y'] + self_height / 2
        y2: float = other.pos['y'] + other_height / 2

        distance: float = math.sqrt(((x1 - x2)**2) + ((y1 - y2)**2))
        
        threshold: float = (self_width / 2) + (other_width / 2)

        if distance < threshold:
            return True
        return False
    
    def respawn(self, x, y) -> None:
         self.pos['x'] = x
         self.pos['y'] = y
