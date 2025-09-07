import math
import problems.get_maps as get_maps


def get_map_neighbours(node):
    neighbours = []

    # Check nde exists
    if node in get_maps.graph:
        # Get all immediate neighbours
        conns = get_maps.graph[node]

        # Get only neighbours
        for neighbour, _ in conns:
            neighbours.append(neighbour)

    return neighbours

def map_g_cost(current, neighbour):
    conns = get_maps.graph.get(current, [])
    for n, weight in conns:
        # Check current neighbour
        if n == neighbour:
            return weight
        
    # Else no weight exists so infinity
    return 9999999

def euclidean_heuristic(node, goal):
    x1, y1 = get_maps.coords[node]
    x2, y2 = get_maps.coords[goal]
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2) * 100

def manhattan_heuristic(node, goal):
    x1, y1 = get_maps.coords[node]
    x2, y2 = get_maps.coords[goal]
    return (abs(x1 - x2) + abs(y1 - y2)) * 100