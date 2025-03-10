import pygame
import time
from queue import Queue
from grid import Grid
from box_state import BoxState
from box_type import BoxType


class BFS():
    def __init__(self, grid: Grid, slowdown = 0.05):
        self.grid = grid
        self.slowdown = slowdown


    def run(self):
        if self.grid.get_start() == self.grid.get_goal():
            return
        
        queue = Queue()
        queue.put(self.grid.get_start())
        self.grid.set_distance(self.grid.get_start(), 0)

        last_distance = -1
        nodes_expanded = 0

        while not queue.empty():
            nodes_expanded += 1
            current_position = queue.get()
            current_distance = self.grid.get_distance(current_position)

            if current_position == self.grid.get_goal():
                self.__reconstruct_path()
                print(f"Nodes expanded: {nodes_expanded}\nPath length: {self.grid.get_distance(self.grid.get_goal())}")
                return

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


    def __reconstruct_path(self):
        start = self.grid.get_start()
        current = self.grid.get_predecessor(self.grid.get_goal())

        while current != start:
            self.grid.set_type(current, BoxType.PATH, update=True)
            current = self.grid.get_predecessor(current)
