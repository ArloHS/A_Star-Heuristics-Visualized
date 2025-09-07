import random
import a_star
import problems.maze as maze_problem
import pygame
import asyncio
import platform
import math
import numpy as np

def get_hf(name):
    if  name == "MANHATTAN":
        return maze_problem.manhattan_heuristic
    elif name == "EUCLIDEAN":
        return maze_problem.euclidean_heuristic
    else:
        print("################## -- ERROR: INCORRECT HEURISTIC -- ##################")
            
pygame.init()
pygame.font.init()

def animate_maze(maze, path, open_nodes, closed_nodes, start, end, window_size=500):
    rows, cols = len(maze), len(maze[0])
    cell_size = window_size / max(rows, cols)
    width, height = cols * cell_size, rows * cell_size
    pygame.init()
    screen = pygame.display.set_mode((int(width), int(height)))
    pygame.display.set_caption("A* Maze Animation")
    clock = pygame.time.Clock()
    FPS = 10

    # Colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    GREEN = (0, 255, 0)
    RED = (255, 0, 0)
    BLUE = (0, 0, 255)

    inset = max(1, cell_size / 50)

    async def main():
        running = True
        step = 0
        path_index = 0
        exploration_steps = len(open_nodes) + len(closed_nodes)
        total_steps = exploration_steps + (len(path) if path else 0)
        while running and step < total_steps:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Draw maze
            screen.fill(WHITE)
            for r in range(rows):
                for c in range(cols):
                    if maze[r][c] == 1:
                        pygame.draw.rect(screen, BLACK, (c*cell_size, r*cell_size, cell_size, cell_size))

            # Draw explored (closed) nodes
            for node in closed_nodes[:step]:
                pygame.draw.rect(screen, RED, 
                                (node[1]*cell_size + inset, node[0]*cell_size + inset, 
                                 cell_size - 2*inset, cell_size - 2*inset))

            # Draw exploring (open) nodes
            for node in open_nodes[:step]:
                if node in closed_nodes[:step]:
                    continue
                pygame.draw.rect(screen, GREEN, 
                                (node[1]*cell_size + inset, node[0]*cell_size + inset, 
                                 cell_size - 2*inset, cell_size - 2*inset))

            # Draw path
            if path and step >= exploration_steps:
                for r, c in path[:path_index + 1]:
                    pygame.draw.rect(screen, BLUE, 
                                    (c*cell_size + inset, r*cell_size + inset, 
                                     cell_size - 2*inset, cell_size - 2*inset))
                path_index = min(path_index + 1, len(path) - 1)

            # Draw grid lines
            for r in range(rows + 1):
                pygame.draw.line(screen, BLACK, (0, r*cell_size), (width, r*cell_size), max(1, int(cell_size / 25)))
            for c in range(cols + 1):
                pygame.draw.line(screen, BLACK, (c*cell_size, 0), (c*cell_size, height), max(1, int(cell_size / 25)))

            # Draw start (green dot) and end (red dot)
            start_x, start_y = start[1] * cell_size + cell_size / 2, start[0] * cell_size + cell_size / 2
            end_x, end_y = end[1] * cell_size + cell_size / 2, end[0] * cell_size + cell_size / 2
            pygame.draw.circle(screen, GREEN, (start_x, start_y), cell_size / 4)
            pygame.draw.circle(screen, RED, (end_x, end_y), cell_size / 4)

            pygame.display.flip()
            clock.tick(FPS)
            step += 1
            await asyncio.sleep(1.0 / FPS)

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            clock.tick(FPS)
        pygame.quit()

    if platform.system() == "Emscripten":
        asyncio.ensure_future(main())
    else:
        asyncio.run(main())

def animate_map(graph, coords, path, open_nodes, closed_nodes, start, end):
    # Window dimensions
    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600
    
    # attempting to handle outliers
    x_vals = [x for x, y in coords.values()]
    y_vals = [y for x, y in coords.values()]
    min_x = np.percentile(x_vals, 5) if len(x_vals) > 1 else min(x_vals)
    max_x = np.percentile(x_vals, 95) if len(x_vals) > 1 else max(x_vals)
    min_y = np.percentile(y_vals, 5) if len(y_vals) > 1 else min(y_vals)
    max_y = np.percentile(y_vals, 95) if len(y_vals) > 1 else max(y_vals)
    
    def scale_coord(coord):
        x, y = coord
        margin_x, margin_y = 100, 100
        range_x = max_x - min_x if max_x != min_x else 1
        range_y = max_y - min_y if max_y != min_y else 1
        norm_x = (x - min_x) / range_x
        norm_y = (y - min_y) / range_y
        scaled_x = np.clip(norm_x, 0, 1) * (WINDOW_WIDTH - 2 * margin_x) + margin_x
        scaled_y = np.clip(norm_y, 0, 1) * (WINDOW_HEIGHT - 2 * margin_y) + margin_y
        return (scaled_x, WINDOW_HEIGHT - scaled_y)
    
    # Window display
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Map Pathfinding Animation")
    clock = pygame.time.Clock()
    
    # Colors
    DARK_GRAY = (50, 50, 50)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    BRIGHT_GREEN = (0, 200, 0)
    YELLOW = (255, 255, 0)
    RED = (255, 0, 0)
    BLUE = (0, 0, 255)
    GOLD = (255, 215, 0)
    PURPLE = (128, 0, 128)
    
    screen.fill(DARK_GRAY)
    
    # Draw grid
    for x in range(0, WINDOW_WIDTH, 50):
        pygame.draw.line(screen, (80, 80, 80), (x, 0), (x, WINDOW_HEIGHT), 1)
    for y in range(0, WINDOW_HEIGHT, 50):
        pygame.draw.line(screen, (80, 80, 80), (0, y), (WINDOW_WIDTH, y), 1)
    
    # Draw all edges WITH weights
    for city in graph:
        for (neighbor, weight) in graph[city]:
            start_pos = scale_coord(coords[city])
            end_pos = scale_coord(coords[neighbor])
            pygame.draw.line(screen, BLACK, start_pos, end_pos, 3)
            mid_pos = ((start_pos[0] + end_pos[0]) / 2, (start_pos[1] + end_pos[1]) / 2)
            font = pygame.font.Font(None, 18)
            weight_text = font.render(str(weight), True, WHITE)
            screen.blit(weight_text, (mid_pos[0] - 10, mid_pos[1] - 10))
    
    # Draw cities
    city_positions = {}
    for city, (x, y) in coords.items():
        pos = scale_coord((x, y))
        city_positions[city] = pos
        pygame.draw.circle(screen, BLUE, (int(pos[0]), int(pos[1])), 12, 1)
        font = pygame.font.Font(None, 20)
        text = font.render(city, True, WHITE)
        # Adjust text position to avoid overlap
        text_pos = (pos[0] + 15, pos[1] - 20)
        screen.blit(text, text_pos)
    
    # Animation now
    current_open = set()
    current_closed = set()
    path_segments = [(path[i], path[i+1]) for i in range(len(path)-1)] if path else []
    
    for i, node in enumerate(path + list(open_nodes) + list(closed_nodes)):
        if node in path:
            if i < len(path) - 1:
                start_pos = city_positions[path[i]]
                end_pos = city_positions[path[i+1]]
                pygame.draw.line(screen, BRIGHT_GREEN, start_pos, end_pos, 4)
            pos = city_positions[node]
            pygame.draw.circle(screen, BRIGHT_GREEN, (int(pos[0]), int(pos[1])), 18, 1)
            pygame.draw.circle(screen, BRIGHT_GREEN, (int(pos[0]), int(pos[1])), 15)
        elif node in open_nodes and node not in current_closed:
            current_open.add(node)
            pos = city_positions[node]
            pygame.draw.circle(screen, YELLOW, (int(pos[0]), int(pos[1])), 18, 1)
            pygame.draw.circle(screen, YELLOW, (int(pos[0]), int(pos[1])), 15)
        elif node in closed_nodes:
            current_closed.add(node)
            pos = city_positions[node]
            pygame.draw.circle(screen, RED, (int(pos[0]), int(pos[1])), 18, 1)
            pygame.draw.circle(screen, RED, (int(pos[0]), int(pos[1])), 15)
        
        pygame.display.flip()
        clock.tick(2)
    
    start_pos = city_positions[start]
    end_pos = city_positions[end]
    star_points = [
        (start_pos[0], start_pos[1] - 20),
        (start_pos[0] + 7, start_pos[1] - 7),
        (start_pos[0] + 20, start_pos[1] - 7),
        (start_pos[0] + 10, start_pos[1]),
        (start_pos[0] + 15, start_pos[1] + 20),
        (start_pos[0], start_pos[1] + 10),
        (start_pos[0] - 15, start_pos[1] + 20),
        (start_pos[0] - 10, start_pos[1]),
        (start_pos[0] - 20, start_pos[1] - 7),
        (start_pos[0] - 7, start_pos[1] - 7)
    ]
    pygame.draw.polygon(screen, GOLD, star_points, 2)
    pygame.draw.polygon(screen, GOLD, star_points)
    diamond_points = [
        (end_pos[0], end_pos[1] - 20),
        (end_pos[0] + 20, end_pos[1]),
        (end_pos[0], end_pos[1] + 20),
        (end_pos[0] - 20, end_pos[1])
    ]
    pygame.draw.polygon(screen, PURPLE, diamond_points, 2)
    pygame.draw.polygon(screen, PURPLE, diamond_points)

    start_text = pygame.font.Font(None, 20).render("Start", True, WHITE)
    end_text = pygame.font.Font(None, 20).render("End", True, WHITE)
    screen.blit(start_text, (start_pos[0] + 25, start_pos[1] - 20))
    screen.blit(end_text, (end_pos[0] + 25, end_pos[1] - 20))
    
    pygame.display.flip()