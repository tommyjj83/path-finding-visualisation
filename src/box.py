import pygame
from src.box_type import BoxType
from src.box_state import BoxState
from src.position import Position

INFINITY = 10**10


class Box:
    def __init__(self, row: int, column: int, width: float, box_type: BoxType):
        self.width = width
        self.x = column * width
        self.y = row * width
        self.box_type = box_type
        self.box_state = BoxState.NOT_FOUND
        self.predecessor = Position(INFINITY, INFINITY)
        self.distance = INFINITY


    def draw(self, window):
        if self.box_type == BoxType.REGULAR:
            pygame.draw.rect(window, self.box_state.value, (self.x, self.y, self.width, self.width))
        else:
            pygame.draw.rect(window, self.box_type.value, (self.x, self.y, self.width, self.width))


    def is_available(self) -> bool:
        return self.box_type != BoxType.WALL and self.box_state == BoxState.NOT_FOUND
    

    def is_regular_not_closed(self) -> bool:
        return self.box_type != BoxType.WALL and self.box_state != BoxState.CLOSED
    
    def not_found(self) -> bool:
        return self.box_type != BoxType.WALL and self.box_state == BoxState.NOT_FOUND
