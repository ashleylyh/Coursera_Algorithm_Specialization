#!/usr/bin/env python3
"""
Karger Min-Cut (Random Contraction)
- Input format: each line = u  v1  v2  v3 ...
  * first token is the vertex label (1..200)
  * remaining tokens are neighbors of u
- We keep each undirected edge exactly once by recording only pairs with v > u.
- Algorithm: repeat many trials; in each trial randomly contract edges until 2
  supernodes remain; the count of remaining cross-edges is the cut size.
"""

import sys
import random
from typing import List, Tuple, Set, Optional

Edge = Tuple[int, int]

# ------------------------------ DSU (Union-Find) ------------------------------ #

class DSU:
    """Disjoint Set Union with path compression and union by rank."""
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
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
        return True

# ------------------------------ I/O Utilities -------------------------------- #

def read_edges_once(path: str) -> List[Edge]:
    """
    Read the adjacency-list file and return a list of undirected edges (0-based).
    Each edge (u, v) is included exactly once by keeping only v > u from the file.
    """
    edges: List[Edge] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            u = int(parts[0])
            for token in parts[1:]:
                v = int(token)
                if v > u:                # keep each undirected edge exactly once
                    edges.append((u - 1, v - 1))  # convert to 0-based
    return edges

def infer_num_vertices(edges: List[Edge]) -> int:
    """Infer number of vertices from edge endpoints (works for 1..N labeled graphs)."""
    if not edges:
        return 0
    return max(max(u, v) for u, v in edges) + 1

# ------------------------------ Karger Trial --------------------------------- #

def karger_single_trial(n: int, edges: List[Edge], rng: random.Random) -> int:
    """
    Run one contraction trial:
      - Maintain components in DSU
      - Randomly choose edges; if endpoints are in different components, union them
      - Stop when only 2 components remain
      - Count edges crossing the final 2 components
    """
    dsu = DSU(n)
    components = n
    m = len(edges)

    # Contract until only two supernodes remain
    while components > 2:
        e = edges[rng.randrange(m)]
        if dsu.union(e[0], e[1]):
            components -= 1

    # Count cross-edges between the two remaining supernodes
    cut = 0
    for a, b in edges:
        if dsu.find(a) != dsu.find(b):
            cut += 1
    return cut

def karger_min_cut(path: str, trials: int = 200, seed: Optional[int] = None) -> int:
    edges = read_edges_once(path)
    n = infer_num_vertices(edges)
    if n <= 1:
        return 0

    base_rng = random.Random(seed)
    best = float("inf")

    for _ in range(trials):
        # Fresh RNG per trial to diversify even with a fixed base seed
        trial_rng = random.Random(base_rng.getrandbits(64))
        cut = karger_single_trial(n, edges, trial_rng)
        if cut < best:
            best = cut

    return int(best)

# --------------------------------- CLI --------------------------------------- #

def main() -> None:
    # if len(sys.argv) < 2 or len(sys.argv) > 4:
    #     print("Usage: python karger_min_cut.py <graph.txt> [trials] [seed]")
    #     sys.exit(1)

    path = "./kargerMinCut.txt"
    trials = 200
    seed = 30

    result = karger_min_cut(path, trials=trials, seed=seed)
    print(result)

if __name__ == "__main__":
    main()
