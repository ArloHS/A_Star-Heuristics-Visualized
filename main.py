import time
from problems import get_maps
import problems.map as map
import problems.maze as maze_problem
import utils
import a_star
import problems.get_mazes as get_mazes
DEBUG = False

####################--< MAZE PROBLEM >--####################
def run_maze_algorithm(name, func, start, end, neighbours_f, cost_f, heuristic_f=None):
    start_time = time.time()
    if name == "A*":
        path, open_nodes, closed_nodes = func(start, end, neighbours_f, cost_f, heuristic_f)
        # Dijkstras
    else:
        path, open_nodes, closed_nodes = func(start, end, neighbours_f, cost_f)
    time_taken = time.time() - start_time
    if path:
        path_cost = calc_path_cost(path, cost_f)
    else:
        0

    total_nodes_visited = len(open_nodes) + len(closed_nodes)

    return path, time_taken, path_cost, total_nodes_visited, open_nodes, closed_nodes

def calc_path_cost(path, cost_f):
    if not path or (len(path) < 2):
        return 0
    
    cost = 0
    for i in range(len(path) - 1):
        cost += cost_f(path[i], path[i+1])

    return cost

def maze():
    # <--- INIT ---> #
    start = (0, 0)
    end = [(9, 9) ,(19, 19), (39, 39)]
    mazes = [get_mazes.maze_10, get_mazes.maze_20, get_mazes.maze_40]
    complexities = ["Low", "Medium", "High"]
    results = []
    heuristics = ["EUCLIDEAN", "MANHATTAN"]

    for i, maze in enumerate(mazes):
        print(f"\n---- Testing {complexities[i]} Complexity Maze ----")
        path_d, time_d, cost_d, nodes_d, open_d, closed_d = run_maze_algorithm("Dijkstras", a_star.dijkstra, start, end[i], 
                                                                     lambda s: maze_problem.get_maze_neighbour(s, maze, DEBUG), 
                                                                     maze_problem.maze_g_cost)
        print("\nDijkstra's Results:")
        if path_d:
            print(f"Time: {time_d:.4f}s, Path Cost: {cost_d:.2f}, Nodes Visited: {nodes_d}")
            utils.animate_maze(maze, path_d, open_d, closed_d, start, end[i])

        else:
            print("No Path Found")

        # Run A* with each heuristic
        for heur in heuristics:
            heuristic_f = maze_problem.manhattan_heuristic if heur == "MANHATTAN" else maze_problem.euclidean_heuristic
            path_a, time_a, cost_a, nodes_a, open_a, closed_a = run_maze_algorithm("A*", a_star.a_star, start, end[i],
                                                                                    lambda s: maze_problem.get_maze_neighbour(s, maze, DEBUG), 
                                                                                    maze_problem.maze_g_cost, heuristic_f)
            print(f"\nA* ({heur}) Results:")
            if path_a:
                print(f"Time: {time_a:.4f}s, Path Cost: {cost_a:.2f}, Nodes Visited: {nodes_a}")
                utils.animate_maze(maze, path_a, open_a, closed_a, start, end[i])
            else:
                print("No Path Found")
            results.append((complexities[i], heur, time_a, cost_a, nodes_a, time_d, cost_d, nodes_d))  

    # Print comparison table
    print("\nComparison Table:")
    print("Complexity | Heuristic | A* Time (s) | A* Cost | A* Nodes | Dijkstra's Time (s) | Dijkstra's Cost | Dijkstra's Nodes")
    for res in results:
        print(f"{res[0]} | {res[1]} | {res[2]:.4f} | {res[3]:.2f} | {res[4]} | {res[5]:.4f} | {res[6]:.2f} | {res[7]}")  

####################--< MAP PROBLEM >--####################
def run_map():
# Get Maps
    maps = [
        ("Low", get_maps.low_complexity_graph, get_maps.low_complexity_coords),
        ("Medium", get_maps.medium_complexity_graph, get_maps.medium_complexity_coords),
        ("High", get_maps.high_complexity_graph, get_maps.high_complexity_coords),
    ]

    results = []

    for complexity, graph, coords in maps:
        # Set graph and coords for curr map
        get_maps.graph = graph
        get_maps.coords = coords
        
        # Define start and end nodes based on graph
        if complexity == "Low":
            start = 'Cape Town'
            end = 'Worcester'
        elif complexity == "Medium":
            start = 'Johannesburg'
            end = 'Polokwane'
        else:  # High
            start = 'Durban'
            end = 'Dundee'

        print(f"\n---- Testing {complexity} Complexity Map ----")
        
        # Dijkstra first
        path_d, time_d, cost_d, nodes_d, open_d, closed_d = run_maze_algorithm(
            "Dijkstras", a_star.dijkstra, start, end,
            map.get_map_neighbours, map.map_g_cost
        )
        print("\nDijkstra's Results:")
        if path_d:
            print(f"Time: {time_d:.7f}s, Path Cost: {cost_d:.2f}, Nodes Visited: {nodes_d}")
            utils.animate_map(graph, coords, path_d, open_d, closed_d, start, end)
        else:
            print("No Path Found")

        # A* with each heuristic
        for heur in ["MANHATTAN", "EUCLIDEAN"]:
            heuristic_f = map.manhattan_heuristic if heur == "MANHATTAN" else map.euclidean_heuristic
            path_a, time_a, cost_a, nodes_a, open_a, closed_a = run_maze_algorithm(
                "A*", a_star.a_star, start, end,
                map.get_map_neighbours, map.map_g_cost, heuristic_f
            )
            print(f"\nA* ({heur}) Results:")
            if path_a:
                print(f"Time: {time_a:.7f}s, Path Cost: {cost_a:.2f}, Nodes Visited: {nodes_a}")
                utils.animate_map(graph, coords, path_a, open_a, closed_a, start, end)
            else:
                print("No Path Found")
            results.append((complexity, heur, time_a, cost_a, nodes_a, time_d, cost_d, nodes_d))

    # Print comparison table stuff
    print("\nComparison Table:")
    print("Complexity | Heuristic | A* Time (s) | A* Cost | A* Nodes | Dijkstra's Time (s) | Dijkstra's Cost | Dijkstra's Nodes")
    for res in results:
        print(f"{res[0]} | {res[1]} | {res[2]:.4f} | {res[3]:.2f} | {res[4]} | {res[5]:.4f} | {res[6]:.2f} | {res[7]}")

####################--< MAIN EXCECUTION >--####################
# maze()
run_map()