import pygame
from box import Box
from box_type import BoxType
from position import Position


class Grid:
    def __init__(self, window_size: int):
        self.window_size = window_size
        self.grid = []
        self.start = Position(-1, -1)
        self.goal = Position(-1, -1)
        self.box_width = -1
    

    def load_grid(self, filepath: str):
        with open(filepath) as file:
            lines = [line.rstrip('\n') for line in file]
        
        input_grid = lines[:-2]
        self.box_width = self.window_size / max(len(input_grid), len(input_grid[0]))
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
        self.grid[self.start.row][self.start.column].set_box_type(BoxType.START)

        _, column, row = lines[-1].split()
        column = column.rstrip(',')
        self.goal = Position(int(row), int(column))
        self.grid[self.goal.row][self.goal.column].set_box_type(BoxType.GOAL)


    def get_start(self):
        return self.start

    
    def get_available_neighbors(self, position: Position):
        neighbors = [position.get_tuple() + offset for offset in [(-1, 0), (1, 0), (0, -1), (0, 1)]]

        return [Position(neighbor[0], neighbor[1]) for neighbor in neighbors if self.grid[neighbor[0]][neighbor[1]].is_available()]
    

    def draw(self, window):
        window.fill((255, 255, 255))
        for row in self.grid:
            for box in row:
                box.draw(window)

        self.__draw_grid(window)
        pygame.display.update()

    
    def __draw_grid(self, window):
        grid_width = len(self.grid[0]) * self.box_width
        grid_height = len(self.grid) * self.box_width

        for i in range(len(self.grid)):
            pygame.draw.line(window, (128, 128, 128), (0, i * self.box_width), (grid_width, i * self.box_width))
        
        for i in range(len(self.grid[0])):
            pygame.draw.line(window, (128, 128, 128), (i * self.box_width, 0), (i * self.box_width, grid_height))
        