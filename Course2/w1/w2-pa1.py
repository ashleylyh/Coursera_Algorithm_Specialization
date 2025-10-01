#!/usr/bin/env python3
"""
Compute the sizes of the 5 largest SCCs using Kosaraju's algorithm (iterative).
Input: each line "u v" is a directed edge u -> v, with vertices labeled 1..875714.
Output: "s1,s2,s3,s4,s5" (largest to 5th largest; pad with zeros if <5 SCCs).

Usage:
    python scc_kosaraju.py <path_to_edges.txt> [N]
If N is omitted, it will be inferred as the maximum label seen.
"""

import sys
from collections import defaultdict
from typing import Dict, List, Iterable

def read_graph_reversed(path: str) -> tuple[Dict[int, List[int]], int]:
    """Build only the reversed graph G^T and return (adj_rev, max_label)."""
    adj_rev: Dict[int, List[int]] = defaultdict(list)
    max_label = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            a, b = s.split()
            u = int(a); v = int(b)
            # reverse edge: v -> u
            adj_rev[v].append(u)
            if u > max_label: max_label = u
            if v > max_label: max_label = v
    return adj_rev, max_label

def read_graph_forward(path: str) -> tuple[Dict[int, List[int]], int]:
    """Build only the forward/original graph G and return (adj, max_label)."""
    adj: Dict[int, List[int]] = defaultdict(list)
    max_label = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            a, b = s.split()
            u = int(a); v = int(b)
            adj[u].append(v)
            if u > max_label: max_label = u
            if v > max_label: max_label = v
    return adj, max_label

def dfs_order_iter(adj: Dict[int, List[int]], start: int, seen: bytearray, finish_stack: List[int]) -> None:
    """
    Iterative DFS on G^T to compute finishing times.
    Push a node to finish_stack when fully explored (postorder).
    """
    if seen[start]:
        return
    stack: List[tuple[int, int]] = [(start, 0)]
    seen[start] = 1
    while stack:
        v, idx = stack[-1]
        nbrs = adj.get(v, ())
        if idx < len(nbrs):
            w = nbrs[idx]
            stack[-1] = (v, idx + 1)
            if not seen[w]:
                seen[w] = 1
                stack.append((w, 0))
        else:
            # done with v
            finish_stack.append(v)
            stack.pop()

def dfs_count_iter(adj: Dict[int, List[int]], start: int, seen: bytearray) -> int:
    """Iterative DFS on G to return the size of the SCC reachable from start."""
    if seen[start]:
        return 0
    size = 0
    stack: List[int] = [start]
    seen[start] = 1
    while stack:
        v = stack.pop()
        size += 1
        for w in adj.get(v, ()):
            if not seen[w]:
                seen[w] = 1
                stack.append(w)
    return size

def kosaraju_top5(path: str, N_hint: int | None = None) -> List[int]:
    # -------- Pass 1: run DFS-Loop on reversed graph to get finishing order --------
    adj_rev, max_label1 = read_graph_reversed(path)
    N = N_hint or max_label1
    seen1 = bytearray(N + 1)  # index 0 unused; nodes are 1..N
    finish_order: List[int] = []

    # Iterate over nodes in decreasing label order (N..1)
    for v in range(N, 0, -1):
        if not seen1[v]:
            dfs_order_iter(adj_rev, v, seen1, finish_order)

    # Free reversed graph to save memory
    adj_rev.clear()

    # -------- Pass 2: run DFS-Loop on original graph in decreasing finishing time --------
    adj, max_label2 = read_graph_forward(path)
    if N_hint is None and max_label2 > N:
        N = max_label2  # in case max label found during forward read is bigger
    seen2 = bytearray(N + 1)
    scc_sizes: List[int] = []

    # Process nodes in order of decreasing finishing time
    for v in reversed(finish_order):
        if v <= N and not seen2[v]:
            sz = dfs_count_iter(adj, v, seen2)
            if sz:
                scc_sizes.append(sz)

    # Sort sizes descending and take top 5, padding with zeros
    scc_sizes.sort(reverse=True)
    while len(scc_sizes) < 5:
        scc_sizes.append(0)
    return scc_sizes[:5]

def main():
    # if len(sys.argv) < 2 or len(sys.argv) > 3:
    #     print("Usage: python scc_kosaraju.py <edges.txt> [N]")
    #     sys.exit(1)
    path = "./SCC.txt"
    N_hint = None

    top5 = kosaraju_top5(path, N_hint)
    # Print as required: comma-separated, no spaces
    print(",".join(str(x) for x in top5))

if __name__ == "__main__":
    main()
