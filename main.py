# main.py

import pygame
import random
from constants import *
from maze_generator import MazeGenerator
from maze_visualizer import MazeVisualizer
import copy

def main():
    """
    Entry point for the program.

    - Builds one random maze.
    - Copies it into the rest of the MazeGenerators so all solvers
      work on the exact same layout.
    - Starts the visualizer loop.
    """
    pygame.init()

    # Create the maze generators (all will share the same layout later).
    maze_generators = [MazeGenerator(MAZE_COLUMNS, MAZE_ROWS) for _ in range(NUMBER_OF_MAZES)]

    # Generate the first maze (random each run).
    maze_generators[0].generate_maze()

    # Copy the maze over to the other MazeGenerators.
    for index in range(1, NUMBER_OF_MAZES):
        maze_generators[index].grid = copy.deepcopy(maze_generators[0].grid)

        # Preserve start and finish positions.
        start_row = maze_generators[0].start_cell.row_index
        start_col = maze_generators[0].start_cell.column_index
        finish_row = maze_generators[0].finish_cell.row_index
        finish_col = maze_generators[0].finish_cell.column_index

        maze_generators[index].start_cell = maze_generators[index].grid[start_row][start_col]
        maze_generators[index].finish_cell = maze_generators[index].grid[finish_row][finish_col]

        maze_generators[index].wall_list = maze_generators[0].wall_list.copy()

    # Launch the visualization loop.
    visualizer = MazeVisualizer(maze_generators)
    visualizer.run()

if __name__ == "__main__":
    main()
