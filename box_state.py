from enum import Enum

class BoxState(Enum):
    NOT_FOUND = [255, 255, 255]
    OPENED = (0, 255, 0)
    CLOSED = (255, 0, 0)
