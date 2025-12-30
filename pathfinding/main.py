from maze_generator import Maze
from pathfinding import bfs, dfs, astar
from game_interface import compare_algorithms
from animation import animate_three_algorithms
from game_interface import bfs_with_tracking, dfs_with_tracking, astar_with_tracking

from pygame import pygame_visualize

import matplotlib.pyplot as plt
def main():
    maze = Maze(20, 20)
    maze.generate_random()

    start = (0, 0)
    goal = (19, 19)

    compare_algorithms(maze.grid, start, goal)
    animate_three_algorithms(maze.grid, start, goal, delay=0.25)

    visited, path = astar_with_tracking(maze.grid, start, goal)
    pygame_visualize(maze.grid, visited, path, start, goal)

if __name__ == "__main__":
    main()