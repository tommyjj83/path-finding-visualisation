import math
from src.position import Position


def euclidean(position: Position, goal: Position):
        row2 = math.pow(position.row - goal.row, 2)
        column2 = math.pow(position.column - goal.column, 2)

        return math.sqrt(row2 + column2)


def manhattan(position: Position, goal: Position):
        return abs(position.row - goal.row) + abs(position.column - goal.column)
