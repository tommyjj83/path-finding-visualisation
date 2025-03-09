import pygame
import time
from grid import Grid

WINDOW_SIZE = 1200


def main():
    grid = Grid(WINDOW_SIZE)
    grid.load_grid("dataset/42.txt")

    window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    grid.draw(window)
    time.sleep(10)


if __name__ == '__main__':
    try:
        main()
    except Exception as exception:
        print(f"Uncaught error: {str(exception)}")
