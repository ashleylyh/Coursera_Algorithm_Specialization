#!/usr/bin/env python3
# dijkstra_undirected.py
#
# Input format (undirected, weighted):
#   Each line: "u  v1,w1  v2,w2  ..."  (whitespace-separated; neighbors are "vertex,weight")
# Example:
#   6  141,8200  56,9310  52,3243
#
# Usage:
#   python dijkstra_undirected.py graph.txt

import sys
import math
import heapq
from typing import Dict, List, Tuple

TargetVertices = [7, 37, 59, 82, 99, 115, 133, 165, 188, 197]
INF = 10**18  # internal "infinite" distance

def read_graph(path: str) -> Dict[int, List[Tuple[int, int]]]:
    """Read the adjacency list file into a dict: adj[u] = [(v, w), ...]."""
    adj: Dict[int, List[Tuple[int, int]]] = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            parts = s.split()
            u = int(parts[0])
            nbrs: List[Tuple[int, int]] = []
            for token in parts[1:]:
                v_str, w_str = token.split(",")
                v = int(v_str)
                w = int(w_str)
                nbrs.append((v, w))
            adj[u] = nbrs
    return adj

def dijkstra(adj: Dict[int, List[Tuple[int, int]]], src: int) -> Dict[int, int]:
    """Standard heap-based Dijkstra. Returns dict of shortest distances from src."""
    # Collect all vertex labels present (some may appear only as neighbors)
    vertices = set(adj.keys())
    for u in adj:
        for v, _ in adj[u]:
            vertices.add(v)

    dist = {v: INF for v in vertices}
    dist[src] = 0
    pq: List[Tuple[int, int]] = [(0, src)]  # (distance, vertex)

    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue  # stale entry
        for v, w in adj.get(u, []):
            nd = d + w
            if nd < dist.get(v, INF):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python dijkstra_undirected.py <graph.txt>")
    #     sys.exit(1)

    path = 'dijkstraData.txt'  # sys.argv[1]
    adj = read_graph(path)
    dist = dijkstra(adj, src=1)

    # Build outputs, using 1,000,000 if unreachable or missing
    out_vals = []
    for v in TargetVertices:
        d = dist.get(v, INF)
        out_vals.append(str(d if d < INF else 1000000))

    print(",".join(out_vals))

if __name__ == "__main__":
    main()
