from flask import Flask, render_template, jsonify, request
from BFS import bfs
from DFS import dfs
from Astar import a_star, WeightedGraph, manhattan_distance
from Graph import Graph
import random

app = Flask(__name__)


def generate_maze_graph(rows, cols, wall_probability=0.25):
    """
    Generate a random maze as a grid graph that is guaranteed to be solvable.
    Returns graph, start, goal, and walls set.

    Uses BFS to verify a path exists, regenerating walls if needed.
    """
    start = (0, 0)
    goal = (rows - 1, cols - 1)

    max_attempts = 10
    for attempt in range(max_attempts):
        graph = Graph()
        walls = set()

        # First pass: identify all walls
        for r in range(rows):
            for c in range(cols):
                node = (r, c)
                # Random walls (but not at start/goal or their immediate neighbors)
                # Protect immediate neighbors of start and goal to increase solvability
                if node != start and node != goal:
                    # Don't place walls adjacent to start or goal
                    adjacent_to_critical = False
                    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        neighbor = (r + dr, c + dc)
                        if neighbor == start or neighbor == goal:
                            adjacent_to_critical = True
                            break

                    if not adjacent_to_critical and random.random() < wall_probability:
                        walls.add(node)

        # Second pass: build graph edges only between non-wall cells
        for r in range(rows):
            for c in range(cols):
                node = (r, c)

                # Skip walls - they shouldn't have any edges
                if node in walls:
                    continue

                # Add edges to non-wall neighbors (up, down, left, right)
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        neighbor = (nr, nc)
                        # Only add edge if neighbor is NOT a wall
                        if neighbor not in walls:
                            graph.addEdge(node, neighbor)

        # Verify path exists using BFS
        from BFS import bfs
        path, _ = bfs(graph, start, goal)

        if path is not None:
            return graph, start, goal, walls

    # If we couldn't generate a solvable maze, create one with no walls
    graph = Graph()
    walls = set()
    for r in range(rows):
        for c in range(cols):
            node = (r, c)
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    neighbor = (nr, nc)
                    graph.addEdge(node, neighbor)

    return graph, start, goal, walls


def generate_weighted_maze_graph(rows, cols, wall_probability=0.25):
    """
    Generate weighted graph for A* algorithm that is guaranteed to be solvable.
    Returns graph, start, goal, and walls set.
    """
    start = (0, 0)
    goal = (rows - 1, cols - 1)

    max_attempts = 10
    for attempt in range(max_attempts):
        graph = WeightedGraph()
        walls = set()

        # First pass: identify all walls
        for r in range(rows):
            for c in range(cols):
                node = (r, c)
                # Random walls (but not at start/goal or their immediate neighbors)
                if node != start and node != goal:
                    # Don't place walls adjacent to start or goal
                    adjacent_to_critical = False
                    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        neighbor = (r + dr, c + dc)
                        if neighbor == start or neighbor == goal:
                            adjacent_to_critical = True
                            break

                    if not adjacent_to_critical and random.random() < wall_probability:
                        walls.add(node)

        # Second pass: set positions and build graph edges for non-wall cells
        for r in range(rows):
            for c in range(cols):
                node = (r, c)

                # Skip walls - they shouldn't have any edges or positions
                if node in walls:
                    continue

                # Set position for heuristic
                graph.setPosition(node, r, c)

                # Add weighted edges (weight = 1 for uniform cost)
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        neighbor = (nr, nc)
                        # Only add edge if neighbor is NOT a wall
                        if neighbor not in walls:
                            graph.addEdge(node, neighbor, 1)

        # Verify path exists using A*
        def heuristic(node, goal, positions):
            if node in positions and goal in positions:
                return manhattan_distance(positions[node], positions[goal])
            return 0

        path, _, _ = a_star(graph, start, goal, heuristic)

        if path is not None:
            return graph, start, goal, walls

    # If we couldn't generate a solvable maze, create one with no walls
    graph = WeightedGraph()
    walls = set()
    for r in range(rows):
        for c in range(cols):
            node = (r, c)
            graph.setPosition(node, r, c)
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    neighbor = (nr, nc)
                    graph.addEdge(node, neighbor, 1)

    return graph, start, goal, walls


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/solve', methods=['POST'])
def solve_maze():
    """
    Solve maze with specified algorithm.

    Request JSON:
    {
        "algorithm": "bfs" | "dfs" | "astar",
        "rows": int,
        "cols": int,
        "seed": int (optional)
    }
    """
    data = request.json
    algorithm = data.get('algorithm', 'bfs')
    rows = data.get('rows', 20)
    cols = data.get('cols', 30)
    seed = data.get('seed')

    if seed is not None:
        random.seed(seed)

    # Generate maze
    if algorithm == 'astar':
        graph, start, goal, walls = generate_weighted_maze_graph(rows, cols)
    else:
        graph, start, goal, walls = generate_maze_graph(rows, cols)

    # Run algorithm
    result = {}

    if algorithm == 'bfs':
        path, visited_order = bfs(graph, start, goal)
        result = {
            'path': [{'r': r, 'c': c} for r, c in path] if path else [],
            'visited': [{'r': r, 'c': c} for r, c in visited_order],
            'found': path is not None
        }

    elif algorithm == 'dfs':
        path, visited_order = dfs(graph, start, goal)
        result = {
            'path': [{'r': r, 'c': c} for r, c in path] if path else [],
            'visited': [{'r': r, 'c': c} for r, c in visited_order],
            'found': path is not None
        }

    elif algorithm == 'astar':
        def heuristic(node, goal, positions):
            if node in positions and goal in positions:
                return manhattan_distance(positions[node], positions[goal])
            return 0

        path, cost, visited_order = a_star(graph, start, goal, heuristic)
        result = {
            'path': [{'r': r, 'c': c} for r, c in path] if path else [],
            'visited': [{'r': v[0][0], 'c': v[0][1]} for v in visited_order],
            'found': path is not None,
            'cost': cost if path else None
        }

    # Add maze info
    result['maze'] = {
        'rows': rows,
        'cols': cols,
        'start': {'r': start[0], 'c': start[1]},
        'goal': {'r': goal[0], 'c': goal[1]},
        'walls': [{'r': r, 'c': c} for r, c in walls]
    }

    return jsonify(result)


@app.route('/api/solve-all', methods=['POST'])
def solve_all():
    """
    Solve same maze with all three algorithms for comparison.
    """
    data = request.json
    rows = data.get('rows', 20)
    cols = data.get('cols', 30)
    seed = data.get('seed', random.randint(0, 999999))

    results = {}

    # Run each algorithm with same seed
    for algo in ['bfs', 'dfs', 'astar']:
        random.seed(seed)

        if algo == 'astar':
            graph, start, goal, walls = generate_weighted_maze_graph(rows, cols)

            def heuristic(node, goal, positions):
                if node in positions and goal in positions:
                    return manhattan_distance(positions[node], positions[goal])
                return 0

            path, cost, visited_order = a_star(graph, start, goal, heuristic)
            results[algo] = {
                'path': [{'r': r, 'c': c} for r, c in path] if path else [],
                'visited': [{'r': v[0][0], 'c': v[0][1]} for v in visited_order],
                'found': path is not None,
                'cost': cost if path else None
            }
        else:
            graph, start, goal, walls = generate_maze_graph(rows, cols)

            if algo == 'bfs':
                path, visited_order = bfs(graph, start, goal)
            else:  # dfs
                path, visited_order = dfs(graph, start, goal)

            results[algo] = {
                'path': [{'r': r, 'c': c} for r, c in path] if path else [],
                'visited': [{'r': r, 'c': c} for r, c in visited_order],
                'found': path is not None
            }

    # Add maze info (same for all algorithms)
    results['maze'] = {
        'rows': rows,
        'cols': cols,
        'start': {'r': start[0], 'c': start[1]},
        'goal': {'r': goal[0], 'c': goal[1]},
        'walls': [{'r': r, 'c': c} for r, c in walls],
        'seed': seed
    }

    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
