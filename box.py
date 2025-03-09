import pygame
from box_type import BoxType
from box_state import BoxState
from position import Position


class Box:
    def __init__(self, row: int, column: int, width: int, box_type: BoxType):
        self.position = Position(row, column)
        self.width = width
        self.x = column * width
        self.y = row * width
        self.box_type = box_type
        self.box_state = BoxState.NOT_FOUND


    def set_box_type(self, new_box_type: BoxType):
        self.box_type = new_box_type

    
    def set_box_state(self, new_box_state: BoxState):
        self.box_state = new_box_state


    def draw(self, window):
        if self.box_type == BoxType.REGULAR:
            pygame.draw.rect(window, self.box_state.value, (self.x, self.y, self.width, self.width))
        else:
            pygame.draw.rect(window, self.box_type.value, (self.x, self.y, self.width, self.width))


    def is_available(self) -> bool:
        return self.box_type != BoxType.WALL and self.box_state == NOT_FOUND
