#!/usr/bin/env python3
# prim_mst.py
#
# Input format:
#   [number_of_nodes] [number_of_edges]
#   u v w
#   u v w
#   ...
#
# Output:
#   Single integer: total cost of the (minimum) spanning tree.
#   If the graph is disconnected, prints the sum over all components.

import sys
import heapq
from typing import Dict, List, Tuple

Adj = Dict[int, List[Tuple[int, int]]]

def read_graph(path: str) -> Tuple[int, Adj]:
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline().strip().split()
        if len(first) != 2:
            raise ValueError("First line must be: [number_of_nodes] [number_of_edges]")
        n, m = map(int, first)

        adj: Adj = {i: [] for i in range(1, n + 1)}
        for _ in range(m):
            line = f.readline()
            if not line:
                break
            u, v, w = map(int, line.split())
            # undirected
            adj[u].append((v, w))
            adj[v].append((u, w))
    return n, adj

def prim_mst_cost(n: int, adj: Adj) -> int:
    visited = [False] * (n + 1)
    total_cost = 0

    for start in range(1, n + 1):
        if visited[start]:
            continue

        # Start a new component (forest-safe)
        visited[start] = True
        pq: List[Tuple[int, int]] = []  # (weight, to)
        for v, w in adj[start]:
            heapq.heappush(pq, (w, v))

        while pq:
            w, v = heapq.heappop(pq)
            if visited[v]:
                continue
            # add edge (implicitly) to MST
            visited[v] = True
            total_cost += w
            for to, w2 in adj[v]:
                if not visited[to]:
                    heapq.heappush(pq, (w2, to))

    return total_cost

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python prim_mst.py <graph.txt>")
    #     sys.exit(1)
    path = "./edges.txt"

    n, adj = read_graph(path=path)
    cost = prim_mst_cost(n, adj)
    print(cost)

if __name__ == "__main__":
    main()
