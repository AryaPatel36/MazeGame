from collections import deque

class BFSSolver:
    """
    Solver that uses Breadth-First Search (BFS) to find the shortest path.
    """
    
    def __init__(self, maze_generator):
        """
        Initialize BFS with the maze.

        Sets up the queue and prepares the start cell.
        """
        self.maze = maze_generator
        self.start_cell = self.maze.start_cell
        self.finish_cell = self.maze.finish_cell
        self.queue = deque()             
        self.search_complete = False     

        self.maze.reset_cells_for_solving()

        self.start_cell.distance = 0
        self.queue.append(self.start_cell)
        self.start_cell.bfs_explored = True

    def step(self):
        """
        Run one step of BFS.

        Expands the next cell in the queue and explores neighbors.
        """
        if self.queue and not self.search_complete:
            current_cell = self.queue.popleft()

            if current_cell == self.finish_cell:
                self.search_complete = True
                self.reconstruct_path()
                return

            neighbors = self.get_accessible_neighbors(current_cell)
            for neighbor in neighbors:
                if neighbor.distance is None:
                    neighbor.distance = current_cell.distance + 1
                    neighbor.previous = current_cell
                    neighbor.bfs_explored = True
                    self.queue.append(neighbor)

            current_cell.bfs_explored = False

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

    def reconstruct_path(self):
        """
        Mark the BFS path from finish to start.
        """
        cell = self.finish_cell
        while cell != self.start_cell:
            cell.in_bfs_solution_path = True
            cell = cell.previous
        self.start_cell.in_bfs_solution_path = True
