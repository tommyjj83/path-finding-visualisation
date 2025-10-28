from enum import Enum

class BoxType(Enum):
    WALL = (0, 0, 0)
    REGULAR = (255, 255, 255)
    PATH = (0, 0, 255)
    START = (255, 255, 0)
    GOAL = (255, 150, 0)
