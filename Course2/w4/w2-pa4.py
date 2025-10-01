#!/usr/bin/env python3
"""
2-SUM (target range [-10000, 10000]) — Count distinct target values t
such that there exist DISTINCT numbers x, y in the input with x + y = t.

Usage:
    python two_sum_range.py numbers.txt

Input:
    - Text file with one integer per line (1,000,000 lines; duplicates allowed)

Output:
    - Single integer: the count of t in [-10000, 10000] achievable by a pair of
      DISTINCT numbers from the file.
"""

import sys
from collections import Counter
from bisect import bisect_left, bisect_right

T_LO, T_HI = -10000, 10000

def count_two_sum_targets(path: str) -> int:
    # Read all numbers; keep counts (to check distinctness when x == y)
    nums = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s:
                nums.append(int(s))
    cnt = Counter(nums)

    # Sorted unique values for fast range queries
    uniq = sorted(cnt.keys())

    found_t = set()

    # For each x, candidate y must be in [T_LO - x, T_HI - x]
    for x in uniq:
        lo = T_LO - x
        hi = T_HI - x

        L = bisect_left(uniq, lo)
        R = bisect_right(uniq, hi)  # exclusive

        # Iterate y in the window; ensure distinctness
        for y in uniq[L:R]:
            if y == x:
                # Need at least two occurrences of x to form x+x
                if cnt[x] < 2:
                    continue
            t = x + y
            # t is automatically in [T_LO, T_HI] by construction, but keep guard:
            if T_LO <= t <= T_HI:
                found_t.add(t)

    return len(found_t)

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python two_sum_range.py <numbers.txt>")
    #     sys.exit(1)
    path = "./2sum.txt"
    ans = count_two_sum_targets(path)
    print(ans)

if __name__ == "__main__":
    main()
