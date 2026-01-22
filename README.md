# Maze Solver Visualization Demo

A visual demonstration of search algorithms solving mazes for CIS 2210.

## Overview

Watch BFS, DFS, and A* race to solve the same maze side-by-side. See how each algorithm explores differently and why A* is often the most efficient.

| Algorithm | Strategy | Optimal? |
|-----------|----------|----------|
| BFS | Explore level by level | Yes |
| DFS | Go deep, then backtrack | No |
| A* | Use heuristic to guide search | Yes |

## File Structure

```
├── Graph.py      # Graph data structure
├── BFS.py        # Breadth-First Search
├── DFS.py        # Depth-First Search
└── Astar.py      # A* Search
```

## Run

```bash
python3 BFS.py
python3 DFS.py
python3 Astar.py
```
