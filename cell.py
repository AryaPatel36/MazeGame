class Cell:
    """
    Represents one cell in the maze grid.
    Holds wall info and flags for BFS/DFS searches.
    """
    
    def __init__(self, column_index, row_index):
        """
        Create a new cell at (column_index, row_index).
        """
        self.column_index = column_index  
        self.row_index = row_index        
        self.walls = [True, True, True, True]  
        self.visited = False             


        self.distance = None             
        self.previous = None             
        self.in_bfs_solution_path = False    
        self.bfs_explored = False            

        self.dfs_visited = False             
        self.in_dfs_solution_path = False    
        self.dfs_explored = False            
        self.previous_dfs = None             
