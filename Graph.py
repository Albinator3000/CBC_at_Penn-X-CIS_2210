from collections import defaultdict

class Graph:

    def __init__(self):
        self.graph = defaultdict(list)

    def addEdge(self, u, v):
        """Add a directed edge from u to v"""
        self.graph[u].append(v)

    def addUndirectedEdge(self, u, v):
        """Add an undirected edge between u and v"""
        self.graph[u].append(v)
        self.graph[v].append(u)

    def getNeighbors(self, node):
        """Return list of neighbors for a node"""
        return self.graph[node]

    def getNodes(self):
        """Return all nodes in the graph"""
        return list(self.graph.keys())
