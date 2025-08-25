import pygame
from constants import *
from bfs_solver import BFSSolver
from dfs_solver import DFSSolver

class MazeVisualizer:
    """
    Handles rendering and animation of maze generation + solving.
    """

    def __init__(self, maze_generators):
        """
        Set up pygame window and store maze generators.
        """
        self.maze_generators = maze_generators
        self.screen = pygame.display.set_mode((2 * MAZE_WIDTH + SEPARATOR_WIDTH, SCREEN_HEIGHT))  
        pygame.display.set_caption("Maze Generation and Solving Visualization")
        self.clock = pygame.time.Clock()
        self.running = True

        self.bfs_solver = None  
        self.dfs_solver = None  

        self.maze_generation_complete = [False for _ in self.maze_generators]

    def draw_separators(self):
        """
        Draw the divider between the BFS and DFS mazes.
        """
        separator_x = MAZE_WIDTH 
        pygame.draw.rect(self.screen, COLOR_GRAY, (separator_x, 0, SEPARATOR_WIDTH, SCREEN_HEIGHT))

    def draw_mazes(self):
        """
        Render both mazes side by side.
        """
        for index in range(2):  
            horizontal_offset = index * (MAZE_WIDTH + SEPARATOR_WIDTH)  
            maze_generator = self.maze_generators[index]

            for row in maze_generator.grid:
                for cell in row:
                    x_pixel = cell.column_index * CELL_SIZE + horizontal_offset
                    y_pixel = cell.row_index * CELL_SIZE

                    if index == 0:
                        cell_color = self.get_bfs_cell_color(cell, maze_generator)
                    elif index == 1:
                        cell_color = self.get_dfs_cell_color(cell, maze_generator)

                    pygame.draw.rect(self.screen, cell_color, (x_pixel, y_pixel, CELL_SIZE, CELL_SIZE))

                    wall_thickness = 2  
                    if cell.walls[0]: 
                        pygame.draw.line(self.screen, COLOR_BLACK, (x_pixel, y_pixel), (x_pixel + CELL_SIZE, y_pixel), wall_thickness)
                    if cell.walls[1]:  
                        pygame.draw.line(self.screen, COLOR_BLACK, (x_pixel + CELL_SIZE, y_pixel), (x_pixel + CELL_SIZE, y_pixel + CELL_SIZE), wall_thickness)
                    if cell.walls[2]:  
                        pygame.draw.line(self.screen, COLOR_BLACK, (x_pixel + CELL_SIZE, y_pixel + CELL_SIZE), (x_pixel, y_pixel + CELL_SIZE), wall_thickness)
                    if cell.walls[3]:  
                        pygame.draw.line(self.screen, COLOR_BLACK, (x_pixel, y_pixel + CELL_SIZE), (x_pixel, y_pixel), wall_thickness)

    def get_bfs_cell_color(self, cell, maze_generator):
        """
        Pick color for BFS maze cells (solution path, explored, start/finish).
        """
        if cell.in_bfs_solution_path:
            return COLOR_BLUE  
        elif cell.bfs_explored:
            return COLOR_YELLOW  
        elif cell == maze_generator.start_cell:
            return COLOR_GREEN  
        elif cell == maze_generator.finish_cell:
            return COLOR_RED    
        elif cell.visited:
            return COLOR_WHITE  
        else:
            return COLOR_BLACK  

    def get_dfs_cell_color(self, cell, maze_generator):
        """
        Pick color for DFS maze cells (solution path, explored, start/finish).
        """
        if cell.in_dfs_solution_path:
            return COLOR_PURPLE  
        elif cell.dfs_explored:
            return COLOR_ORANGE  
        elif cell == maze_generator.start_cell:
            return COLOR_GREEN   
        elif cell == maze_generator.finish_cell:
            return COLOR_RED     
        elif cell.visited:
            return COLOR_WHITE   
        else:
            return COLOR_BLACK   

    def run(self):
        """
        Main loop: builds the maze and runs the solvers.
        """
        while self.running:
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            if not self.maze_generation_complete[0]:
                if self.maze_generators[0].wall_list:
                    self.maze_generators[0].step()
                    for i in range(1, len(self.maze_generators)):
                        self.maze_generators[i].copy_state_from(self.maze_generators[0])
                else:
                    self.maze_generation_complete[0] = True
                    for mg in self.maze_generators:
                        mg.reset_cells_for_solving()
                    self.maze_generation_complete = [True] * len(self.maze_generators)

            if self.maze_generation_complete[0]:
                if self.bfs_solver is None:
                    self.bfs_solver = BFSSolver(self.maze_generators[0])
                else:
                    self.bfs_solver.step()

            if self.maze_generation_complete[1]:
                if self.dfs_solver is None:
                    self.dfs_solver = DFSSolver(self.maze_generators[1])
                else:
                    self.dfs_solver.step()

            self.screen.fill(COLOR_BLACK)
            self.draw_separators()
            self.draw_mazes()
            pygame.display.flip()

        pygame.quit()
