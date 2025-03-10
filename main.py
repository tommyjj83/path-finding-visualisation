import pygame
from grid import Grid
from a_star import AStar
from bfs import BFS
from dfs import DFS
from greedy_algorithm import GreedyAlgorithm
from random_search import RandomSearch


WINDOW_SIZE = 1000


def main():
    window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))

    grid = Grid(WINDOW_SIZE, window)
    grid.load_grid("dataset/220.txt")
    grid.draw_all()

    algorithm = GreedyAlgorithm(grid, slowdown=0.05)
    algorithm.run()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()


if __name__ == '__main__':
    try:
        main()
    except Exception as exception:
        print(f"Uncaught error: {str(exception)}")
