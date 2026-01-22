from Graph import Graph


def dfs(graph, start, goal):
    """
    Depth-First Search algorithm.

    Uses a LIFO stack - explores as far as possible along each branch
    before backtracking.

    Properties:
    - Complete: No (can get stuck in infinite loops without cycle detection)
    - Optimal: No (may find a longer path first)
    - Time Complexity: O(V + E)
    - Space Complexity: O(V) worst case, O(bm) where b=branching, m=max depth

    Args:
        graph: Graph object with adjacency list
        start: Starting node
        goal: Target node to find

    Returns:
        tuple: (path, visited_order) or (None, visited_order) if no path
    """
    # LIFO stack stores (current_node, path_to_node)
    frontier = [(start, [start])]

    # Track visited nodes to avoid cycles
    visited = set()

    # Track order of exploration (for visualization)
    visited_order = []

    while frontier:
        # Pop from end (LIFO)
        current, path = frontier.pop()

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        # Goal test
        if current == goal:
            return path, visited_order

        # Expand neighbors (reversed to maintain left-to-right order)
        for neighbor in reversed(graph.getNeighbors(current)):
            if neighbor not in visited:
                frontier.append((neighbor, path + [neighbor]))

    # No path found
    return None, visited_order


def dfs_recursive(graph, start, goal, visited=None, path=None, visited_order=None):
    """
    Recursive implementation of DFS.

    More intuitive but limited by Python's recursion depth.
    """
    if visited is None:
        visited = set()
    if path is None:
        path = [start]
    if visited_order is None:
        visited_order = []

    visited.add(start)
    visited_order.append(start)

    if start == goal:
        return path, visited_order

    for neighbor in graph.getNeighbors(start):
        if neighbor not in visited:
            result, visited_order = dfs_recursive(
                graph, neighbor, goal,
                visited, path + [neighbor], visited_order
            )
            if result:
                return result, visited_order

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

    print("=== DFS Demo (Iterative) ===")
    print("Graph: A-B-E")
    print("       | | |")
    print("       C-D-F")
    print()

    start, goal = 'A', 'F'
    path, visited_order = dfs(g, start, goal)

    print(f"Finding path from {start} to {goal}")
    print(f"Visited order: {' -> '.join(visited_order)}")
    print(f"Path found: {' -> '.join(path) if path else 'No path'}")
    print(f"Path length: {len(path) - 1 if path else 'N/A'} edges")

    print()
    print("=== DFS Demo (Recursive) ===")
    path2, visited_order2 = dfs_recursive(g, start, goal)
    print(f"Visited order: {' -> '.join(visited_order2)}")
    print(f"Path found: {' -> '.join(path2) if path2 else 'No path'}")
