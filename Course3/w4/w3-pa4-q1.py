#!/usr/bin/env python3
# knapsack_dp.py
#
# Usage:
#   python knapsack_dp.py knapsack.txt
#
# Input format:
#   [capacity] [number_of_items]
#   [value_1] [weight_1]
#   [value_2] [weight_2]
#   ...
#
# Output:
#   Single integer: maximum achievable value (optimal knapsack solution).

import sys

def read_knapsack(path: str):
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline().strip().split()
        if len(first) != 2:
            raise ValueError("First line must be: [capacity] [number_of_items]")
        capacity, n = map(int, first)
        items = []
        for line in f:
            if not line.strip():
                continue
            v, w = map(int, line.split())
            items.append((v, w))
    if len(items) != n:
        # not fatal, but warn
        # print(f"Warning: declared {n} items but read {len(items)}")
        pass
    return capacity, items

def knapsack(capacity, items):
    dp = [0] * (capacity + 1)
    for value, weight in items:
        # iterate backward to avoid reusing item
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python knapsack_dp.py <knapsack.txt>")
    #     sys.exit(1)
    path = "./knapsack1.txt"

    capacity, items = read_knapsack(path)
    ans = knapsack(capacity, items)
    print(ans)

if __name__ == "__main__":
    main()
