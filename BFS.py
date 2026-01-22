from Graph import Graph
from collections import deque


def bfs(graph, start, goal):
    """
    Breadth-First Search algorithm.

    Uses a FIFO queue - explores all neighbors at current depth
    before moving to nodes at the next depth level.

    Properties:
    - Complete: Yes (will find a solution if one exists)
    - Optimal: Yes (for unweighted graphs - finds shortest path)
    - Time Complexity: O(V + E)
    - Space Complexity: O(V)

    Args:
        graph: Graph object with adjacency list
        start: Starting node
        goal: Target node to find

    Returns:
        tuple: (path, visited_order) or (None, visited_order) if no path
    """
    # FIFO queue stores (current_node, path_to_node)
    frontier = deque([(start, [start])])

    # Track visited nodes to avoid cycles
    visited = set()
    visited.add(start)

    # Track order of exploration (for visualization)
    visited_order = [start]

    while frontier:
        # Dequeue from front (FIFO)
        current, path = frontier.popleft()

        # Goal test
        if current == goal:
            return path, visited_order

        # Expand neighbors
        for neighbor in graph.getNeighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                visited_order.append(neighbor)
                frontier.append((neighbor, path + [neighbor]))

    # No path found
    return None, visited_order


# Demo / Test
if __name__ == "__main__":
    # Create a sample graph
    #
    #     A --- B --- E
    #     |     |     |
    #     C --- D --- F
    #
    g = Graph()
    g.addUndirectedEdge('A', 'B')
    g.addUndirectedEdge('A', 'C')
    g.addUndirectedEdge('B', 'D')
    g.addUndirectedEdge('B', 'E')
    g.addUndirectedEdge('C', 'D')
    g.addUndirectedEdge('D', 'F')
    g.addUndirectedEdge('E', 'F')

    print("=== BFS Demo ===")
    print("Graph: A-B-E")
    print("       |   | |")
    print("       C-D-F")
    print()

    start, goal = 'A', 'F'
    path, visited_order = bfs(g, start, goal)

    print(f"Finding path from {start} to {goal}")
    print(f"Visited order: {' -> '.join(visited_order)}")
    print(f"Path found: {' -> '.join(path) if path else 'No path'}")
    print(f"Path length: {len(path) - 1 if path else 'N/A'} edges")
