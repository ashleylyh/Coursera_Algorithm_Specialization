#!/usr/bin/env python3
# apsp_shortest_shortest.py
#
# Usage:
#   python apsp_shortest_shortest.py g1.txt g2.txt g3.txt
#
# Input format (per file):
#   n m
#   u v w
#   u v w
#   ...
#
# Output:
#   Single line:
#     - If all graphs have negative cycles: "NULL"
#     - Else: the smallest "shortest shortest path" among the graphs with no negative cycle.

import sys
import math
import heapq
from typing import List, Tuple, Dict

INF = 10**30

def read_graph(path: str) -> Tuple[int, List[Tuple[int,int,int]]]:
    """Return (n, edges) with 1-based vertices; edges are (u, v, w)."""
    edges = []
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline().strip().split()
        if len(first) != 2:
            raise ValueError(f"{path}: first line must be 'n m'")
        n, m = map(int, first)
        for line in f:
            if not line.strip():
                continue
            u, v, w = map(int, line.split())
            edges.append((u, v, w))
    return n, edges

def bellman_ford_potentials(n: int, edges: List[Tuple[int,int,int]]) -> Tuple[bool, List[int]]:
    """
    Add super-source 0 -> i with 0 cost and run Bellman-Ford.
    Return (has_negative_cycle, potentials h[0..n]).
    If negative cycle reachable from super-source: report True.
    """
    # h size n+1 with index 0..n (0 is super-source)
    h = [0] * (n + 1)
    # Compose edges including super-source
    bf_edges = [(0, i, 0) for i in range(1, n+1)] + edges

    # Relax n times; if improves on (n)th, negative cycle exists.
    for _ in range(n):
        updated = False
        for u, v, w in bf_edges:
            if h[u] + w < h[v]:
                h[v] = h[u] + w
                updated = True
        if not updated:
            break
    else:
        # One more pass to detect negative cycle
        for u, v, w in bf_edges:
            if h[u] + w < h[v]:
                return True, h
    return False, h

def build_adj(n: int, edges: List[Tuple[int,int,int]]) -> List[List[Tuple[int,int]]]:
    adj = [[] for _ in range(n+1)]
    for u, v, w in edges:
        adj[u].append((v, w))
    return adj

def dijkstra(n: int, adj: List[List[Tuple[int,int]]], src: int) -> List[int]:
    dist = [INF] * (n + 1)
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

def shortest_shortest_path(path: str) -> Tuple[bool, int]:
    """
    For a graph file, return (has_negative_cycle, shortest_shortest_path_value_if_valid).
    If negative cycle: (True, 0) — caller ignores value.
    """
    n, edges = read_graph(path)

    # 1) Bellman-Ford potentials
    has_neg_cycle, h = bellman_ford_potentials(n, edges)
    if has_neg_cycle:
        return True, 0

    # 2) Reweight edges: w' = w + h[u] - h[v] (non-negative)
    rew_adj = [[] for _ in range(n+1)]
    for u, v, w in edges:
        wprime = w + h[u] - h[v]
        # non-negativity is guaranteed if no negative cycles exist
        rew_adj[u].append((v, wprime))

    # 3) Run Dijkstra from each vertex on reweighted graph
    best = INF
    for s in range(1, n+1):
        dprime = dijkstra(n, rew_adj, s)
        # Convert back: d(u,v) = d'(u,v) - h[u] + h[v]
        for v in range(1, n+1):
            if dprime[v] < INF:
                real = dprime[v] - h[s] + h[v]
                if real < best:
                    best = real

    return False, best if best < INF else INF

def main():
    # if len(sys.argv) < 2:
    #     print("Usage: python apsp_shortest_shortest.py <graph1.txt> [graph2.txt] [graph3.txt]")
    #     sys.exit(1)
    path1 = "./g1.txt"
    path2 = "./g2.txt"
    path3 = "./g3.txt"
    sys.argv = [sys.argv[0], path1, path2, path3]
    results = []
    for path in sys.argv[1:]:
        neg, val = shortest_shortest_path(path)
        if neg:
            # print(f"{path}: negative cycle detected")
            continue
        results.append(val)

    if not results:
        print("NULL")
    else:
        print(min(results))

if __name__ == "__main__":
    main()
