from Graph import Graph
import heapq


class WeightedGraph:
    """Graph with weighted edges for A* and UCS algorithms."""

    def __init__(self):
        self.graph = {}  # {node: [(neighbor, weight), ...]}
        self.positions = {}  # {node: (x, y)} for heuristic calculations

    def addEdge(self, u, v, weight=1):
        """Add a directed weighted edge from u to v."""
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append((v, weight))

    def addUndirectedEdge(self, u, v, weight=1):
        """Add an undirected weighted edge between u and v."""
        self.addEdge(u, v, weight)
        self.addEdge(v, u, weight)

    def setPosition(self, node, x, y):
        """Set node position for heuristic calculation."""
        self.positions[node] = (x, y)

    def getNeighbors(self, node):
        """Return list of (neighbor, weight) tuples."""
        return self.graph.get(node, [])


def manhattan_distance(pos1, pos2):
    """Manhattan distance heuristic (for grid-based graphs)."""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])


def euclidean_distance(pos1, pos2):
    """Euclidean distance heuristic."""
    return ((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2) ** 0.5


def a_star(graph, start, goal, heuristic_func=None):
    """
    A* Search algorithm.

    Uses f(n) = g(n) + h(n) where:
    - g(n) = actual cost from start to n
    - h(n) = estimated cost from n to goal (heuristic)

    Properties:
    - Complete: Yes (if branching factor is finite)
    - Optimal: Yes (if heuristic is admissible and consistent)
    - Time Complexity: O(b^d) where b=branching factor, d=depth
    - Space Complexity: O(b^d)

    Args:
        graph: WeightedGraph object
        start: Starting node
        goal: Target node
        heuristic_func: Function(node, goal, positions) -> estimated cost
                       If None, uses Euclidean distance

    Returns:
        tuple: (path, cost, visited_order) or (None, inf, visited_order)
    """
    if heuristic_func is None:
        def heuristic_func(node, goal, positions):
            if node in positions and goal in positions:
                return euclidean_distance(positions[node], positions[goal])
            return 0  # No heuristic if positions not set

    # Priority queue: (f_score, counter, node, path, g_score)
    # Counter breaks ties to ensure FIFO behavior for equal f_scores
    counter = 0
    start_h = heuristic_func(start, goal, graph.positions)
    frontier = [(start_h, counter, start, [start], 0)]

    # Track best g_score to each node
    g_scores = {start: 0}

    # Track visited nodes and order
    visited = set()
    visited_order = []

    while frontier:
        f_score, _, current, path, g_score = heapq.heappop(frontier)

        if current in visited:
            continue

        visited.add(current)
        visited_order.append((current, g_score, f_score))

        # Goal test
        if current == goal:
            return path, g_score, visited_order

        # Expand neighbors
        for neighbor, weight in graph.getNeighbors(current):
            if neighbor in visited:
                continue

            new_g = g_score + weight

            # Only explore if this path is better
            if neighbor not in g_scores or new_g < g_scores[neighbor]:
                g_scores[neighbor] = new_g
                h = heuristic_func(neighbor, goal, graph.positions)
                f = new_g + h
                counter += 1
                heapq.heappush(frontier, (f, counter, neighbor, path + [neighbor], new_g))

    # No path found
    return None, float('inf'), visited_order


def uniform_cost_search(graph, start, goal):
    """
    Uniform Cost Search (UCS) - A* with h(n) = 0.

    Dijkstra's algorithm for finding shortest path.
    """
    return a_star(graph, start, goal, heuristic_func=lambda n, g, p: 0)


def greedy_best_first(graph, start, goal, heuristic_func=None):
    """
    Greedy Best-First Search - uses only h(n), ignores g(n).

    Fast but not optimal - can miss shorter paths.
    """
    if heuristic_func is None:
        def heuristic_func(node, goal, positions):
            if node in positions and goal in positions:
                return euclidean_distance(positions[node], positions[goal])
            return 0

    counter = 0
    start_h = heuristic_func(start, goal, graph.positions)
    frontier = [(start_h, counter, start, [start])]

    visited = set()
    visited_order = []

    while frontier:
        h_score, _, current, path = heapq.heappop(frontier)

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            # Calculate actual path cost
            cost = 0
            for i in range(len(path) - 1):
                for neighbor, weight in graph.getNeighbors(path[i]):
                    if neighbor == path[i + 1]:
                        cost += weight
                        break
            return path, cost, visited_order

        for neighbor, weight in graph.getNeighbors(current):
            if neighbor not in visited:
                h = heuristic_func(neighbor, goal, graph.positions)
                counter += 1
                heapq.heappush(frontier, (h, counter, neighbor, path + [neighbor]))

    return None, float('inf'), visited_order


# Demo / Test
if __name__ == "__main__":
    # Create the Romania map example from AIMA textbook
    #
    #              Oradea
    #                |
    #              Zerind----Arad
    #                         |
    #              Sibiu-----Timisoara
    #             /    \
    #        Fagaras   Rimnicu
    #           |         |
    #        Bucharest---Pitesti
    #
    g = WeightedGraph()

    # Add edges with distances
    g.addUndirectedEdge('Arad', 'Zerind', 75)
    g.addUndirectedEdge('Arad', 'Sibiu', 140)
    g.addUndirectedEdge('Arad', 'Timisoara', 118)
    g.addUndirectedEdge('Zerind', 'Oradea', 71)
    g.addUndirectedEdge('Oradea', 'Sibiu', 151)
    g.addUndirectedEdge('Sibiu', 'Fagaras', 99)
    g.addUndirectedEdge('Sibiu', 'Rimnicu', 80)
    g.addUndirectedEdge('Fagaras', 'Bucharest', 211)
    g.addUndirectedEdge('Rimnicu', 'Pitesti', 97)
    g.addUndirectedEdge('Pitesti', 'Bucharest', 101)
    g.addUndirectedEdge('Rimnicu', 'Craiova', 146)
    g.addUndirectedEdge('Craiova', 'Pitesti', 138)

    # Set positions (approximate coordinates for heuristic)
    g.setPosition('Arad', 91, 492)
    g.setPosition('Zerind', 108, 531)
    g.setPosition('Oradea', 131, 571)
    g.setPosition('Sibiu', 207, 457)
    g.setPosition('Timisoara', 94, 410)
    g.setPosition('Fagaras', 305, 449)
    g.setPosition('Rimnicu', 233, 410)
    g.setPosition('Pitesti', 320, 368)
    g.setPosition('Craiova', 253, 288)
    g.setPosition('Bucharest', 400, 327)

    print("=== A* Search Demo ===")
    print("Romania Map - Finding path from Arad to Bucharest")
    print()

    start, goal = 'Arad', 'Bucharest'

    # A* Search
    path, cost, visited = a_star(g, start, goal)
    print("A* Search:")
    print(f"  Path: {' -> '.join(path)}")
    print(f"  Cost: {cost}")
    print(f"  Nodes explored: {len(visited)}")
    print()

    # Uniform Cost Search (for comparison)
    path_ucs, cost_ucs, visited_ucs = uniform_cost_search(g, start, goal)
    print("Uniform Cost Search (UCS):")
    print(f"  Path: {' -> '.join(path_ucs)}")
    print(f"  Cost: {cost_ucs}")
    print(f"  Nodes explored: {len(visited_ucs)}")
    print()

    # Greedy Best-First (for comparison)
    path_greedy, cost_greedy, visited_greedy = greedy_best_first(g, start, goal)
    print("Greedy Best-First Search:")
    print(f"  Path: {' -> '.join(path_greedy)}")
    print(f"  Cost: {cost_greedy}")
    print(f"  Nodes explored: {len(visited_greedy)}")
    print()

    print("=== Comparison ===")
    print(f"A* explores {len(visited)} nodes, finds optimal path with cost {cost}")
    print(f"UCS explores {len(visited_ucs)} nodes, finds optimal path with cost {cost_ucs}")
    print(f"Greedy explores {len(visited_greedy)} nodes, finds path with cost {cost_greedy}")
