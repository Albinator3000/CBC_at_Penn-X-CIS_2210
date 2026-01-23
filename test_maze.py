#!/usr/bin/env python3
"""
Test script to verify maze generation and pathfinding algorithms work correctly.
"""

from app import generate_maze_graph, generate_weighted_maze_graph
from BFS import bfs
from DFS import dfs
from Astar import a_star, manhattan_distance
import random


def test_simple_maze():
    """Test with a small, simple maze."""
    print("=" * 60)
    print("Testing Simple 5x5 Maze")
    print("=" * 60)

    random.seed(42)  # Reproducible results
    rows, cols = 5, 5

    # Test BFS
    print("\n--- BFS ---")
    graph, start, goal, walls = generate_maze_graph(rows, cols)
    print(f"Start: {start}, Goal: {goal}")
    print(f"Walls: {sorted(walls)}")
    print(f"Start neighbors: {graph.getNeighbors(start)}")
    print(f"Goal neighbors: {graph.getNeighbors(goal)}")

    path, visited = bfs(graph, start, goal)
    print(f"Path found: {path is not None}")
    if path:
        print(f"Path: {path}")
        print(f"Path length: {len(path)}")
    print(f"Nodes visited: {len(visited)}")

    # Test DFS
    print("\n--- DFS ---")
    random.seed(42)
    graph, start, goal, walls = generate_maze_graph(rows, cols)
    path, visited = dfs(graph, start, goal)
    print(f"Path found: {path is not None}")
    if path:
        print(f"Path: {path}")
        print(f"Path length: {len(path)}")
    print(f"Nodes visited: {len(visited)}")

    # Test A*
    print("\n--- A* ---")
    random.seed(42)
    graph, start, goal, walls = generate_weighted_maze_graph(rows, cols)

    def heuristic(node, goal, positions):
        if node in positions and goal in positions:
            return manhattan_distance(positions[node], positions[goal])
        return 0

    path, cost, visited = a_star(graph, start, goal, heuristic)
    print(f"Path found: {path is not None}")
    if path:
        print(f"Path: {path}")
        print(f"Path cost: {cost}")
    print(f"Nodes visited: {len(visited)}")


def visualize_maze(rows, cols, walls, path=None, visited=None):
    """Print a simple ASCII visualization of the maze."""
    print()
    for r in range(rows):
        for c in range(cols):
            node = (r, c)
            if node == (0, 0):
                print('S', end=' ')  # Start
            elif node == (rows-1, cols-1):
                print('G', end=' ')  # Goal
            elif node in walls:
                print('#', end=' ')  # Wall
            elif path and node in path:
                print('*', end=' ')  # Path
            elif visited and node in visited:
                print('.', end=' ')  # Visited
            else:
                print(' ', end=' ')  # Empty
        print()
    print()


def test_with_visualization():
    """Test with visualization."""
    print("\n" + "=" * 60)
    print("Visual Test - 8x8 Maze")
    print("=" * 60)

    random.seed(123)
    rows, cols = 8, 8

    graph, start, goal, walls = generate_maze_graph(rows, cols)

    print("\nMaze Layout (S=Start, G=Goal, #=Wall):")
    visualize_maze(rows, cols, walls)

    print("Running BFS...")
    path, visited = bfs(graph, start, goal)

    if path:
        print(f"\n✓ Path found! Length: {len(path)}, Explored: {len(visited)} nodes")
        print("\nPath visualization (*=path, .=visited):")
        visualize_maze(rows, cols, walls, path=path, visited=visited)
    else:
        print("\n✗ No path found (maze might be unsolvable)")
        print("\nVisited nodes:")
        visualize_maze(rows, cols, walls, visited=visited)


if __name__ == "__main__":
    test_simple_maze()
    test_with_visualization()
    print("\n" + "=" * 60)
    print("Tests complete!")
    print("=" * 60)
