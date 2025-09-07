from heapq import heappop, heappush

# start: starting state
# end: ending goal state
# neighbours_f: function that returns list of neighbouring states
# cost_f: returns cost between 2 states
# heuristic_f: estimates cost from current state to end state
def a_star(start, end, neighbours_f, cost_f, heuristic_f):
    # Min heap for nodes to explore by f score 
    open_list = [(0, start)]
    # Best known g score for each node
    g_scores = {start: 0}
    # F scores for each node 
    f_scores = {start: heuristic_f(start, end)}
    # Nodes already explored
    closed = set()
    # Reconstrcut path parents
    arrived_from = {}
    # To track for visualisation
    open_nodes = []
    closed_nodes = []

    # Iterates while heap is full
    while(open_list):
        # get current node and its fscore
        f_score, current = heappop(open_list)
        # End condition
        if current == end:
            return get_path_found(arrived_from, current), open_nodes, closed_nodes
        
        # Current node processed
        closed.add(current)
        closed_nodes.append(current)
        # Iterate through all immediate neighbours
        for neighbour in neighbours_f(current):
            if neighbour in closed:
                continue
            # Temporary possible g score value of current neighbour
            possible_g = g_scores[current] + cost_f(current, neighbour)

            # Checks if the new possible path is better or new
            if neighbour not in g_scores or possible_g < g_scores[neighbour]:
                # best current path to reach this neighbour is through this current node
                arrived_from[neighbour] = current
                # Updates current best g score for neighbour
                g_scores[neighbour] = possible_g
                # Computes and updates neighbours f score 
                f_scores[neighbour] = possible_g + heuristic_f(neighbour, end)
                # Adds f score to heap
                heappush(open_list, (f_scores[neighbour], neighbour))

                open_nodes.append(neighbour)

    # Case no path found
    return None, [], []          
        

def get_path_found(arrived_from, current):        
    path = [current]
    while current in arrived_from:
        current = arrived_from[current]
        path.append(current)

    # returns path taken (reversed to start from initial state)
    return path[::-1]  
 
# Dijkstras Algorithm, Basically A-Star without a heuristic
def dijkstra(start, end, neighbours_f, cost_f):
        # Min heap for nodes to explore by f score 
    open_list = [(0, start)]
    # Best known g score for each node
    g_scores = {start: 0}
    # Nodes already explored
    closed = set()
    # Reconstrcut path parents
    arrived_from = {}
    # To track for visualisation
    open_nodes = []
    closed_nodes = []

        # Iterates while heap is full
    while(open_list):
        # get current node and its fscore
        g_score, current = heappop(open_list)
        # End condition
        if current == end:
            return get_path_found(arrived_from, current), open_nodes, closed_nodes
        
        # Current node processed
        closed.add(current)
        closed_nodes.append(current)
        # Iterate through all immediate neighbours
        for neighbour in neighbours_f(current):
            if neighbour in closed:
                continue
            # Temporary possible g score value of current neighbour
            possible_g = g_scores[current] + cost_f(current, neighbour)

            # Checks if the new possible path is better or new
            if neighbour not in g_scores or possible_g < g_scores[neighbour]:
                # best current path to reach this neighbour is through this current node
                arrived_from[neighbour] = current
                # Updates current best g score for neighbour
                g_scores[neighbour] = possible_g

                # Adds f score to heap
                heappush(open_list, (possible_g, neighbour))

                open_nodes.append(neighbour)

    # Case no path found
    return None, [], []

