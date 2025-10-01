#!/usr/bin/env python3
# knapsack_big_memo.py
#
# Usage:
#   python knapsack_big_memo.py knapsack.txt
#
# Input format:
#   [capacity] [number_of_items]
#   [value_1] [weight_1]
#   [value_2] [weight_2]
#   ...
#
# Output:
#   Single integer: optimal knapsack value.

import sys
from functools import lru_cache

def read_knapsack(path: str):
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline().split()
        if len(first) != 2:
            raise ValueError("First line must be: [capacity] [number_of_items]")
        capacity, n = map(int, first)
        vals = [0] * (n + 1)   # 1-based
        wts  = [0] * (n + 1)
        i = 1
        for line in f:
            if not line.strip():
                continue
            v, w = map(int, line.split())
            vals[i] = v
            wts[i]  = w
            i += 1
            if i > n:
                break
    return capacity, n, vals, wts

def solve_knapsack(capacity: int, n: int, vals, wts) -> int:
    sys.setrecursionlimit(max(10000, n + 1000))

    @lru_cache(maxsize=None)
    def best(i: int, c: int) -> int:
        # best value using items 1..i with capacity c
        if i == 0 or c <= 0:
            return 0
        wi = wts[i]
        vi = vals[i]
        # skip item if too heavy
        if wi > c:
            return best(i - 1, c)
        # choose max of: skip vs take
        without_i = best(i - 1, c)
        with_i    = best(i - 1, c - wi) + vi
        return with_i if with_i > without_i else without_i

    return best(n, capacity)

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python knapsack_big_memo.py <knapsack.txt>")
    #     sys.exit(1)
    path = "./knapsack_big.txt"

    capacity, n, vals, wts = read_knapsack(path)
    ans = solve_knapsack(capacity, n, vals, wts)
    print(ans)

if __name__ == "__main__":
    main()
