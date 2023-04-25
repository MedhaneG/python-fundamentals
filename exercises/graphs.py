"""Graph algorithm implementations."""
from typing import Dict, List, Set, Optional, Tuple
from collections import deque, defaultdict
import heapq


class Graph:
    """Adjacency list graph."""

    def __init__(self, directed=False):
        self.directed = directed
        self._adj: Dict[str, List[Tuple[str, float]]] = defaultdict(list)

    def add_edge(self, u: str, v: str, weight: float = 1.0):
        self._adj[u].append((v, weight))
        if not self.directed:
            self._adj[v].append((u, weight))
        # Ensure nodes exist
        if u not in self._adj:
            self._adj[u] = []
        if v not in self._adj:
            self._adj[v]

    def neighbors(self, node: str):
        return self._adj.get(node, [])

    @property
    def nodes(self) -> Set[str]:
        result = set(self._adj.keys())
        for nbrs in self._adj.values():
            for n, _ in nbrs:
                result.add(n)
        return result


def bfs(graph: Graph, start: str) -> List[str]:
    """Breadth-first search."""
    visited = {start}
    queue = deque([start])
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for nbr, _ in graph.neighbors(node):
            if nbr not in visited:
                visited.add(nbr)
                queue.append(nbr)
    return result


def dfs(graph: Graph, start: str) -> List[str]:
    """Depth-first search."""
    visited = set()
    result = []
    def _visit(node):
        visited.add(node)
        result.append(node)
        for nbr, _ in graph.neighbors(node):
            if nbr not in visited:
                _visit(nbr)
    _visit(start)
    return result


def dijkstra(graph: Graph, start: str) -> Dict[str, float]:
    """Shortest paths from start (Dijkstra)."""
    dist = {n: float("inf") for n in graph.nodes}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist[node]:
            continue
        for nbr, w in graph.neighbors(node):
            nd = d + w
            if nd < dist[nbr]:
                dist[nbr] = nd
                heapq.heappush(pq, (nd, nbr))
    return dist


def has_cycle(graph: Graph) -> bool:
    """Detect cycle (directed graph)."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph.nodes}
    def visit(node):
        color[node] = GRAY
        for nbr, _ in graph.neighbors(node):
            if color[nbr] == GRAY:
                return True
            if color[nbr] == WHITE and visit(nbr):
                return True
        color[node] = BLACK
        return False
    return any(visit(n) for n in graph.nodes if color[n] == WHITE)
