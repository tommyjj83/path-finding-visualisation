import pygame
import time
from grid import Grid
from bfs import BFS

WINDOW_SIZE = 1200


def main():
    window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))

    grid = Grid(WINDOW_SIZE, window)
    grid.load_grid("dataset/220.txt")
    grid.draw_all()

    bfs = BFS(grid)
    bfs.run()

    time.sleep(10)


if __name__ == '__main__':
    try:
        main()
    except Exception as exception:
        print(f"Uncaught error: {str(exception)}")
