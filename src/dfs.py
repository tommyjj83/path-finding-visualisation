import pygame
import time
from src.algorithm import Algorithm
from queue import LifoQueue
from src.grid import Grid
from src.box_state import BoxState


class DFS(Algorithm):
    def __init__(self, grid: Grid, slowdown = 0.05):
        super().__init__(grid, slowdown)


    def run(self):
        to_expand = LifoQueue()
        to_expand.put(self.grid.get_start())
        self.grid.set_distance(self.grid.get_start(), 0)

        last_distance = -1
        nodes_expanded = 0

        while not to_expand.empty():
            current_position = to_expand.get()
            current_distance = self.grid.get_distance(current_position)

            if current_position == self.grid.get_goal():
                self._reconstruct_path()
                print(f"Nodes expanded: {nodes_expanded}\nPath length: {self.grid.get_distance(self.grid.get_goal())}")
                return
            
            nodes_expanded += 1
            neighbors = self.grid.get_available_neighbors(current_position)
            for neighbor in neighbors:
                to_expand.put(neighbor)
                self.grid.set_state(neighbor, BoxState.OPENED)
                self.grid.set_predecessor(neighbor, current_position)
                self.grid.set_distance(neighbor, current_distance + 1)
            
            self.grid.set_state(current_position, BoxState.CLOSED)

            if current_distance != last_distance:
                time.sleep(self.slowdown)
                last_distance = current_distance
                pygame.display.update()

        pygame.display.update()
        print(f"Nodes expanded: {nodes_expanded}\nPath not found")
                