import pygame
from src.box import Box
from src.box_type import BoxType
from src.box_state import BoxState
from src.position import Position

INFINITY = 10**10


class Grid:
    def __init__(self, window_size: int, window):
        self.window_size = window_size
        self.window = window
        self.grid = []
        self.grid_rows = 0
        self.grid_columns = 0
        self.start = Position(INFINITY, INFINITY)
        self.goal = Position(INFINITY, INFINITY)
        self.box_width = INFINITY
    

    def load_grid(self, filepath: str):
        with open(filepath) as file:
            lines = [line.rstrip('\n') for line in file]
        
        if len(lines) < 3:
            raise RuntimeError("File must have at least three lines")
        
        input_grid = lines[:-2]
        if not all(len(row) == len(input_grid[0]) for row in input_grid):
            raise RuntimeError("Grid does not have rows of the same length.")

        self.grid_rows = len(input_grid)
        self.grid_columns = len(input_grid[0])

        self.box_width = self.window_size / max(self.grid_rows, self.grid_columns)
        for row_id, row in enumerate(input_grid):
            self.grid.append([])
            for column_id, box in enumerate(row):
                if box == "X":
                    self.grid[row_id].append(Box(row_id, column_id, self.box_width, BoxType.WALL))
                elif box == " ":
                    self.grid[row_id].append(Box(row_id, column_id, self.box_width, BoxType.REGULAR))
                else:
                    raise ValueError("Unknown character in a grid.")

        _, column, row = lines[-2].split()
        column = column.rstrip(',')
        self.start = Position(int(row), int(column))
        self.set_type(self.start, BoxType.START)

        _, column, row = lines[-1].split()
        column = column.rstrip(',')
        self.goal = Position(int(row), int(column))
        self.set_type(self.goal, BoxType.GOAL)


    def set_state(self, position: Position, state: BoxState, update = False):
        self.__at(position).box_state = state
        self.__at(position).draw(self.window)
        if update:
            pygame.display.update()


    def set_type(self, position: Position, type: BoxType, update = False):
        self.__at(position).box_type = type
        self.__at(position).draw(self.window)
        if update:
            pygame.display.update()


    def set_predecessor(self, position: Position, predecessor: Position):
        self.__at(position).predecessor = predecessor


    def get_predecessor(self, position: Position):
        return self.__at(position).predecessor

    
    def set_distance(self, position: Position, distance: int):
        self.__at(position).distance = distance


    def get_distance(self, position: Position) -> int:
        return self.__at(position).distance
    

    def get_start(self) -> Position:
        return self.start
    
    
    def get_goal(self) -> Position:
        return self.goal
    

    def is_open(self, position: Position) -> bool:
        return self.__at(position).box_state == BoxState.OPENED

    
    def get_available_neighbors(self, position: Position) -> list:
        neighbors = []
        for move in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            neighbor_position = position + Position(*move)
            if not self.__position_is_valid(neighbor_position):
                continue

            neighbors.append(neighbor_position)

        return [neighbor for neighbor in neighbors if self.__at(neighbor).is_available()]
    

    def get_not_closed_neighbors(self, position: Position) -> list:
        neighbors = []
        for move in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            neighbor_position = position + Position(*move)
            if not self.__position_is_valid(neighbor_position):
                continue

            neighbors.append(neighbor_position)

        return [neighbor for neighbor in neighbors if self.__at(neighbor).is_regular_not_closed()]
    

    def get_not_found_neighbors(self, position: Position) -> list:
        neighbors = []
        for move in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            neighbor_position = position + Position(*move)
            if not self.__position_is_valid(neighbor_position):
                continue

            neighbors.append(neighbor_position)

        return [neighbor for neighbor in neighbors if self.__at(neighbor).not_found()]
    

    def draw_all(self):
        self.window.fill(BoxType.WALL.value)
        for row in self.grid:
            for box in row:
                box.draw(self.window)

        self.__draw_grid(self.window)
        pygame.display.update()


    def __position_is_valid(self, position: Position) -> bool:
        return not (position.row < 0 or position.row >= self.grid_rows or position.column < 0 or position.column >= self.grid_columns)


    def __at(self, position: Position):
        if not self.__position_is_valid(position):
            raise IndexError(f"Position {position.column}, {position.row} not in the grid of size {self.grid_columns}x{self.grid_rows}.")
        
        return self.grid[position.row][position.column]


    def __draw_grid(self, window):
        grid_width = self.grid_columns * self.box_width
        grid_height = self.grid_rows * self.box_width

        for i in range(len(self.grid) + 1):
            pygame.draw.line(window, (128, 128, 128), (0, i * self.box_width), (grid_width, i * self.box_width))
        
        for i in range(len(self.grid[0]) + 1):
            pygame.draw.line(window, (128, 128, 128), (i * self.box_width, 0), (i * self.box_width, grid_height))
        