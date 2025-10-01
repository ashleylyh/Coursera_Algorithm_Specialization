#!/usr/bin/env python3
# schedule_diff_tiebreak_weight.py
#
# Usage:
#   python schedule_diff_tiebreak_weight.py jobs.txt
#
# Input format:
#   [number_of_jobs]
#   [w1] [l1]
#   [w2] [l2]
#   ...
#
# Output:
#   Single integer: sum of weighted completion times for the greedy schedule.

import sys
from typing import List, Tuple

def read_jobs(path: str) -> List[Tuple[int, int]]:
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    # first line is the count; we won't rely on it beyond sanity checks
    n = int(lines[0])
    jobs: List[Tuple[int, int]] = []
    for line in lines[1:]:
        w_str, l_str = line.split()
        jobs.append((int(w_str), int(l_str)))
    if len(jobs) != n:
        # Not fatal; many assignment files are consistent, but warn if not.
        # print(f"Warning: declared {n} jobs but read {len(jobs)}", file=sys.stderr)
        pass
    return jobs

def sum_weighted_completion_times(jobs: List[Tuple[int, int]]) -> int:
    """
    jobs: list of (weight, length)
    Order by (w - l) decreasing; tie-break by weight decreasing.
    """
    # Sort key: primary = (w - l), secondary = w; both descending
    jobs_sorted = sorted(jobs, key=lambda wl: (wl[0] - wl[1], wl[0]), reverse=True)

    time = 0
    total = 0
    for w, l in jobs_sorted:
        time += l
        total += w * time
    return total

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python schedule_diff_tiebreak_weight.py <jobs.txt>")
    #     sys.exit(1)
    path = "./jobs.txt"
    jobs = read_jobs(path=path)
    ans = sum_weighted_completion_times(jobs)
    print(ans)

if __name__ == "__main__":
    main()
