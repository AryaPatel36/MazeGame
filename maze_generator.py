import random
import copy
from cell import Cell

class MazeGenerator:
    """
    Generates a maze using a randomized version of Prim's algorithm.
    """
    
    def __init__(self, columns, rows):
        """
        Initialize the generator with given dimensions.
        """
        self.columns = columns
        self.rows = rows
        self.grid = [[Cell(column, row) for column in range(columns)] for row in range(rows)]
        self.wall_list = []
        self.start_cell = None
        self.finish_cell = None

    def generate_maze(self):
        """
        Set up a fresh maze:
        - Reset the grid.
        - Pick start on left edge, finish on right edge.
        - Mark start visited and queue its walls.
        """
        
        self.grid = [[Cell(column, row) for column in range(self.columns)] for row in range(self.rows)]
        self.wall_list = []
        self.start_cell = None
        self.finish_cell = None

        start_row = random.randint(0, self.rows - 1)
        self.start_cell = self.grid[start_row][0]
        self.start_cell.visited = True

        finish_row = random.randint(0, self.rows - 1)
        self.finish_cell = self.grid[finish_row][self.columns - 1]

        self.add_walls_to_list(self.start_cell.column_index, self.start_cell.row_index)

    def add_walls_to_list(self, column, row):
        """
        Add all walls from the cell at (column, row) that border valid cells.
        """
        if row > 0:
            self.wall_list.append((column, row, 0))
        if column < self.columns - 1:
            self.wall_list.append((column, row, 1))
        if row < self.rows - 1:
            self.wall_list.append((column, row, 2))
        if column > 0:
            self.wall_list.append((column, row, 3))

    def step(self):
        """
        Perform one step of Prim's algorithm.
        - Pick a random wall.
        - If it leads to an unvisited cell, remove it and connect the cells.
        - Add that new cell's walls to the list.
        """
        if self.wall_list:
            wall = random.choice(self.wall_list)
            self.wall_list.remove(wall)

            column, row, wall_direction = wall
            current_cell = self.grid[row][column]

            if wall_direction == 0:  
                neighbor_column, neighbor_row = column, row - 1
            elif wall_direction == 1:    
                neighbor_column, neighbor_row = column + 1, row
            elif wall_direction == 2:    
                neighbor_column, neighbor_row = column, row + 1
            else:                       
                neighbor_column, neighbor_row = column - 1, row

            if 0 <= neighbor_column < self.columns and 0 <= neighbor_row < self.rows:
                neighbor_cell = self.grid[neighbor_row][neighbor_column]
                if not neighbor_cell.visited:
                    current_cell.walls[wall_direction] = False
                    opposite_wall = (wall_direction + 2) % 4
                    neighbor_cell.walls[opposite_wall] = False
                    neighbor_cell.visited = True

                    self.add_walls_to_list(neighbor_column, neighbor_row)

    def reset_cells_for_solving(self):
        """
        Reset all per-solver attributes on cells.
        """
        for row in self.grid:
            for cell in row:
                cell.distance = None
                cell.previous = None
                cell.in_bfs_solution_path = False
                cell.bfs_explored = False

                cell.dfs_visited = False
                cell.in_dfs_solution_path = False
                cell.dfs_explored = False
                cell.previous_dfs = None

    def generate_two_identical_mazes(self):
        """
        Generate two identical mazes using the same random seed.
        Returns (first_grid, second_grid).
        """
        seed_value = random.getrandbits(32)  

        random.seed(seed_value)
        self.generate_maze()
        while self.wall_list:
            self.step()
        first_maze = copy.deepcopy(self.grid)

        random.seed(seed_value)
        self.generate_maze()
        while self.wall_list:
            self.step()
        second_maze = copy.deepcopy(self.grid)

        return first_maze, second_maze
    
    def copy_state_from(self, other):
        """
        Copy maze state from another MazeGenerator.
        """
        self.grid = copy.deepcopy(other.grid)
        self.wall_list = other.wall_list.copy()
        self.start_cell = self.grid[other.start_cell.row_index][other.start_cell.column_index]
        self.finish_cell = self.grid[other.finish_cell.row_index][other.finish_cell.column_index]
