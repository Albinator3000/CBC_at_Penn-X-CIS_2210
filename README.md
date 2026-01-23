# Maze Solver Visualization: A*, BFS, DFS w/ Graph Class

A visual demonstration of search algorithms solving mazes for CIS 2210.

## Overview

Watch BFS, DFS, and A* race to solve the same maze side-by-side in an interactive web application. See how each algorithm explores differently and why A* is often the most efficient.

![Demo Visual](Demo_Visual.png)

| Algorithm | Strategy | Optimal? |
|-----------|----------|----------|
| BFS | Explore level by level | Yes |
| DFS | Go deep, then backtrack | No |
| A* | Use heuristic to guide search | Yes |

## File Structure

```
├── Graph.py           # Graph data structure
├── BFS.py             # Breadth-First Search
├── DFS.py             # Depth-First Search
├── Astar.py           # A* Search
├── app.py             # Flask web application
├── templates/
│   └── index.html     # Interactive visualization frontend
└── requirements.txt   # Python dependencies
```

## Setup

1. Activate the virtual environment:
```bash
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run

### Interactive Web App (Recommended)

Launch the web application:
```bash
python app.py
```

Then open your browser to: **http://localhost:5000**

**Features:**
- Side-by-side comparison of all three algorithms
- Adjustable maze size and animation speed
- Real-time visualization of node exploration
- Path statistics (nodes explored, path length, cost)
- Single algorithm or comparison mode

### Command Line Demos

Run individual algorithm demonstrations:
```bash
python BFS.py
python DFS.py
python Astar.py
```
