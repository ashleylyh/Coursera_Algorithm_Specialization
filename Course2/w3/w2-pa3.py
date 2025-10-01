#!/usr/bin/env python3
# median_maintenance.py
#
# Usage:
#   python median_maintenance.py Median.txt
#
# File format: one integer per line (treated as a stream).
# Output: sum of running medians modulo 10000.

import sys
import heapq

def running_median_sum_mod(path: str) -> int:
    # Max-heap for lower half (store as negatives), min-heap for upper half
    low = []   # max-heap via negatives
    high = []  # min-heap
    total = 0

    def rebalance():
        # Keep size invariant: len(low) >= len(high) and difference <= 1
        if len(low) < len(high):
            x = heapq.heappop(high)
            heapq.heappush(low, -x)
        elif len(low) - len(high) > 1:
            x = -heapq.heappop(low)
            heapq.heappush(high, x)

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            x = int(s)

            # Insert
            if not low or x <= -low[0]:
                heapq.heappush(low, -x)
            else:
                heapq.heappush(high, x)

            # Rebalance
            rebalance()

            # Median (lower median when even count)
            median = -low[0]
            total += median

    return total % 10000

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python median_maintenance.py <path_to_input_file>")
    #     sys.exit(1)
    path = "./Median.txt"
    print(running_median_sum_mod(path))

if __name__ == "__main__":
    main()
