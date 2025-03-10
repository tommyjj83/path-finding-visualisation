import pygame
import time
from algorithm import Algorithm
from queue import Queue
from grid import Grid
from box_state import BoxState


class BFS(Algorithm):
    def __init__(self, grid: Grid, slowdown = 0.05):
        super().__init__(grid, slowdown)


    def run(self):
        queue = Queue()
        queue.put(self.grid.get_start())
        self.grid.set_distance(self.grid.get_start(), 0)

        last_distance = -1
        nodes_expanded = 0

        while not queue.empty():
            current_position = queue.get()
            current_distance = self.grid.get_distance(current_position)

            if current_position == self.grid.get_goal():
                self._reconstruct_path()
                print(f"Nodes expanded: {nodes_expanded}\nPath length: {self.grid.get_distance(self.grid.get_goal())}")
                return
            
            nodes_expanded += 1
            neighbors = self.grid.get_available_neighbors(current_position)
            for neighbor in neighbors:
                queue.put(neighbor)
                self.grid.set_state(neighbor, BoxState.OPENED)
                self.grid.set_predecessor(neighbor, current_position)
                self.grid.set_distance(neighbor, current_distance + 1)
            
            self.grid.set_state(current_position, BoxState.CLOSED)

            if current_distance != last_distance:
                time.sleep(self.slowdown)
                last_distance = current_distance
                pygame.display.update()
