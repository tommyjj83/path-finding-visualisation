import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import argparse
import pygame
from src.grid import Grid
from src.algorithm import Algorithm
from src.a_star import AStar
from src.bfs import BFS
from src.dfs import DFS
from src.greedy_algorithm import GreedyAlgorithm
from src.random_search import RandomSearch

WINDOW_SIZE = 1000


def wait():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()


def argument_parser():
    parser = argparse.ArgumentParser(description="Path finding algorithms visualizer")

    parser.add_argument("-a", "--algorithm", type=str, required=True, help="Path finding algorithm to visualize.")
    parser.add_argument("-if", "--input-file", type=str, required=True, default=None, help="File containing the input maze.")
    parser.add_argument("-s", "--slowdown", type=int, default=0, help="Slowdown to use in milliseconds.")

    return parser.parse_args()


def select_algorithm(algorithm: str, grid: Grid, slowdown: int) -> Algorithm:
    match algorithm:
        case "astar":
            pygame.display.set_caption("A* visualization")
            return AStar(grid, slowdown / 1000)
        case "greedy":
            pygame.display.set_caption("Greedy algorithm visualization")
            return GreedyAlgorithm(grid, slowdown / 1000)
        case "random":
            pygame.display.set_caption("Random search visualization")
            return RandomSearch(grid, slowdown / 1000)
        case "bfs":
            pygame.display.set_caption("BFS visualization")
            return BFS(grid, slowdown / 1000)
        case "dfs":
            pygame.display.set_caption("DFS visualization")
            return DFS(grid, slowdown / 1000)
        case _:
            raise ValueError("Unsupported algorithm.")


def main():
    args = argument_parser()
    window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))

    try:
        grid = Grid(WINDOW_SIZE, window)
        grid.load_grid(args.input_file)
        grid.draw_all()

        algorithm = select_algorithm(args.algorithm, grid, args.slowdown)
        algorithm.run()

        wait()
    
    except ValueError as exception:
        print(f"Error: {str(exception)}")

    except RuntimeError as exception:
        print(f"Error: {str(exception)}")

    except KeyError as exception:
        print(f"Error: {str(exception)}")

    except IndexError as exception:
        print(f"Error: {str(exception)}")


if __name__ == '__main__':
    try:
        main()
    except Exception as exception:
        print(f"Uncaught error: {str(exception)}")
