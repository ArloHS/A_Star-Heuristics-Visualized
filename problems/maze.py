import math

# state: (row, col)
# maze: list of lists (0 free, 1 wall)
# Returns: List of valid (row, col) neighbours given a current state
def get_maze_neighbour(state, maze, DEBUG):
    row, col = state
    neighbours = []
    num_rows = get_rows(maze, DEBUG)
    num_cols = get_cols(maze, DEBUG) 
    if (row >= num_rows or col >= num_cols):
        print("Invalid State Position")
        return

    # Directions for up, down, left, right and all diagonals
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    for dir_r, dir_c in directions:
        # Calculate new state
        new_row = row + dir_r
        new_col = col + dir_c
        # Check row
        rows_check =  (0 <= new_row < num_rows)
        # Check col
        cols_check =  (0 <= new_col < num_cols)
        # Check wall collision

        if rows_check and cols_check and (maze[new_row][new_col] == 0):
            neighbours.append((new_row, new_col))

    if (DEBUG):
        print(neighbours)
    return neighbours
    
# Cost per Maze Step
def maze_g_cost(current, neighbour):
    row_d = abs(current[0] - neighbour[0])
    col_d = abs(current[1] - neighbour[1])
    # Check diagonal movement
    if (row_d + col_d == 2):
        # Diagonal cost
        return 1.4
    # Else return non diagonal cost
    return 1

def get_rows(maze, DEBUG):
    if (DEBUG):
        print("Rows: ", len(maze))
    return len(maze)

def get_cols(maze, DEBUG):    
    if (DEBUG):
        print("Cols: ", len(maze[0]))
    return len(maze[0])

def euclidean_heuristic(state, end):
    return math.sqrt((state[0] - end[0])**2 + (state[1] - end[1])**2)

def manhattan_heuristic(state, end):
    return abs(state[0] - end[0]) + abs(state[1] - end[1])