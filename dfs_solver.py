class DFSSolver:
    """
    Solver that uses Depth-First Search (DFS) to find a path.
    """
    
    def __init__(self, maze_generator):
        """
        Initialize DFS with the maze.

        Uses a stack to manage exploration.
        """
        self.maze = maze_generator
        self.start_cell = self.maze.start_cell
        self.finish_cell = self.maze.finish_cell
        self.stack = []                  
        self.search_complete = False     

        self.maze.reset_cells_for_solving()

        self.stack.append(self.start_cell)
        self.start_cell.dfs_explored = True

    def step(self):
        """
        Run one step of DFS.

        Pops the top cell and explores its neighbors.
        """
        if self.stack and not self.search_complete:
            current_cell = self.stack.pop()

            current_cell.dfs_visited = True

            if current_cell == self.finish_cell:
                self.search_complete = True
                self.reconstruct_path(current_cell)
                return

            neighbors = self.get_accessible_neighbors(current_cell)
            for neighbor in neighbors:
                if not neighbor.dfs_visited and not neighbor.dfs_explored:
                    neighbor.previous_dfs = current_cell
                    neighbor.dfs_explored = True
                    self.stack.append(neighbor)

    def get_accessible_neighbors(self, cell):
        """
        Return neighbors of the given cell that are reachable (no wall).
        """
        neighbors = []
        directions = [
            (0, -1, 0),  
            (1, 0, 1),   
            (0, 1, 2),   
            (-1, 0, 3)   
        ]
        for dx, dy, wall_index in directions:
            x, y = cell.column_index + dx, cell.row_index + dy
            if 0 <= x < self.maze.columns and 0 <= y < self.maze.rows:
                neighbor = self.maze.grid[y][x]
                if not cell.walls[wall_index]:
                    neighbors.append(neighbor)
        return neighbors

    def reconstruct_path(self, cell):
        """
        Mark the DFS path from finish to start.
        """
        while cell != self.start_cell:
            cell.in_dfs_solution_path = True
            cell = cell.previous_dfs
        self.start_cell.in_dfs_solution_path = True
