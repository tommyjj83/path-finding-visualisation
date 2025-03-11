import pygame
import math
import time
from algorithm import Algorithm
from priority_queue import PriorityQueue
from grid import Grid
from box_state import BoxState
from position import Position


class AStar(Algorithm):
    def __init__(self, grid: Grid, slowdown = 0.05):
        super().__init__(grid, slowdown)


    def run(self):
        to_expand = PriorityQueue()
        h = self.__h(0, self.grid.get_start())
        to_expand.put(self.grid.get_start(), h)
        self.grid.set_distance(self.grid.get_start(), 0)

        last_distance = -1
        nodes_expanded = 0

        while not to_expand.empty():
            current_position = to_expand.pop()
            current_distance = self.grid.get_distance(current_position)

            if current_position == self.grid.get_goal():
                self._reconstruct_path()
                print(f"Nodes expanded: {nodes_expanded}\nPath length: {self.grid.get_distance(self.grid.get_goal())}")
                return
            
            nodes_expanded += 1
            neighbors = self.grid.get_not_closed_neighbors(current_position)
            for neighbor in neighbors:
                neighbor_distance = current_distance + 1
                if self.grid.is_open(neighbor) and self.grid.get_distance(neighbor) <= neighbor_distance:
                    continue
                
                self.grid.set_predecessor(neighbor, current_position)
                self.grid.set_distance(neighbor, neighbor_distance)

                h = self.__h(neighbor_distance, neighbor)
                if not self.grid.is_open(neighbor):
                    to_expand.put(neighbor, h)
                    self.grid.set_state(neighbor, BoxState.OPENED)
                else:
                    to_expand.update(neighbor, h)
            
            self.grid.set_state(current_position, BoxState.CLOSED)

            if abs(current_distance - last_distance) > 1:
                time.sleep(self.slowdown)
                last_distance = current_distance
                pygame.display.update()

        pygame.display.update()
        print(f"Nodes expanded: {nodes_expanded}\nPath not found")
        

    def __h(self, distance: int, position: Position):
        goal = self.grid.get_goal()

        row2 = math.pow(position.row - goal.row, 2)
        column2 = math.pow(position.column - goal.column, 2)

        return math.sqrt(row2 + column2) + distance
