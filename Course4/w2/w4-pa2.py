#!/usr/bin/env python3
# tsp_held_karp.py
#
# Usage:
#   python tsp_held_karp.py tsp.txt
#
# Input format:
#   [n]
#   x1 y1
#   x2 y2
#   ...
#
# Output:
#   floor(minimum tour length)

import sys
import math
from itertools import combinations

def read_points(path: str):
    with open(path, "r", encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    n = int(lines[0])
    pts = []
    for i in range(1, n + 1):
        x_str, y_str = lines[i].split()
        pts.append((float(x_str), float(y_str)))
    return pts

def euclid_dist_matrix(pts):
    n = len(pts)
    D = [[0.0]*n for _ in range(n)]
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i+1, n):
            xj, yj = pts[j]
            d = math.hypot(xi - xj, yi - yj)
            D[i][j] = D[j][i] = d
    return D

def held_karp_tsp(D):
    """
    Held–Karp DP anchored at node 0.
    dp[mask][j] = min cost to start at 0, visit exactly nodes in 'mask'
                  (mask includes 0 and j), and end at j.
    We store layers by subset size to limit memory.
    """
    n = len(D)
    if n == 1:
        return 0.0

    # Initial layer: subsets {0, j} ending at j
    dp = { (1 << 0) | (1 << j): { j: D[0][j] } for j in range(1, n) }

    # Build up by subset size
    for m in range(3, n + 1):
        new_dp = {}
        # choose m-1 other nodes from 1..n-1 to go with 0
        for subset_tuple in combinations(range(1, n), m - 1):
            mask = 1 << 0
            for v in subset_tuple:
                mask |= (1 << v)
            # end at j in subset (j != 0)
            for j in subset_tuple:
                best = math.inf
                prev_mask = mask ^ (1 << j)
                # try predecessors k in subset, k != j
                prev_row = dp.get(prev_mask)
                if prev_row is None:
                    # no feasible path stored (can happen for small n), skip
                    continue
                for k, cost_to_k in prev_row.items():
                    # k is in prev_mask by construction
                    cand = cost_to_k + D[k][j]
                    if cand < best:
                        best = cand
                if best < math.inf:
                    row = new_dp.get(mask)
                    if row is None:
                        row = {}
                        new_dp[mask] = row
                    row[j] = best
        dp = new_dp  # drop previous layer to save memory

    # Close the tour: from each j back to 0
    full_mask = (1 << n) - 1
    best_tour = math.inf
    last_row = dp.get(full_mask, {})
    for j, cost in last_row.items():
        best_tour = min(best_tour, cost + D[j][0])

    return best_tour

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python tsp_held_karp.py <tsp.txt>")
    #     sys.exit(1)
    path = "./tsp.txt"

    pts = read_points(path)
    D = euclid_dist_matrix(pts)
    best = held_karp_tsp(D)
    print(int(math.floor(best)))

if __name__ == "__main__":
    main()
