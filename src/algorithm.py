from abc import abstractmethod
from src.box_type import BoxType
from src.grid import Grid


class Algorithm:
    def __init__(self, grid: Grid, slowdown = 0.05):
        self.grid = grid
        self.slowdown = slowdown


    @abstractmethod
    def run(self):
        raise NotImplementedError("Must override print_results()")
    

    def _reconstruct_path(self):
        start = self.grid.get_start()
        goal = self.grid.get_goal()
        if start == goal:
            return

        current = self.grid.get_predecessor(goal)
        while current != start:
            self.grid.set_type(current, BoxType.PATH, update=True)
            current = self.grid.get_predecessor(current)
