#!/usr/bin/env python3
# max_spacing_k_clustering.py
#
# Usage:
#   python max_spacing_k_clustering.py distances.txt [k]
# Default k = 4
#
# File format:
#   n
#   i j w
#   ...
# with one edge for every 1 <= i < j <= n

import sys
from typing import List, Tuple

class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n  # number of components

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1
        self.count -= 1
        return True

def read_edges(path: str) -> Tuple[int, List[Tuple[int, int, int]]]:
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline()
        if not first:
            raise ValueError("Empty file")
        n = int(first.strip())
        edges: List[Tuple[int, int, int]] = []
        for line in f:
            if not line.strip():
                continue
            i_str, j_str, w_str = line.split()
            i = int(i_str) - 1  # 0-based
            j = int(j_str) - 1
            w = int(w_str)
            edges.append((w, i, j))
    return n, edges

def max_spacing_k_clustering(n: int, edges: List[Tuple[int, int, int]], k: int = 4) -> int:
    # Sort edges by non-decreasing weight (Kruskal order)
    edges.sort(key=lambda e: e[0])
    dsu = DSU(n)

    for w, u, v in edges:
        ru, rv = dsu.find(u), dsu.find(v)
        if ru == rv:
            continue
        if dsu.count == k:
            # Next smallest edge that connects two different clusters:
            # its weight is the maximum spacing for a k-clustering.
            return w
        dsu.union(ru, rv)

    # If we never hit exactly k clusters before exhausting edges,
    # spacing is undefined for a connected complete graph this shouldn't happen.
    raise RuntimeError("Did not determine spacing (check input).")

def main():
    # if len(sys.argv) < 2 or len(sys.argv) > 3:
    #     print("Usage: python max_spacing_k_clustering.py <distances.txt> [k]")
    #     sys.exit(1)
    path = "./clustering1.txt"

    k = 4

    n, edges = read_edges(path)
    spacing = max_spacing_k_clustering(n, edges, k)
    print(spacing)

if __name__ == "__main__":
    main()
