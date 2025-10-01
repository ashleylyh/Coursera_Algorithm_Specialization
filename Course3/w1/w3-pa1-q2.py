#!/usr/bin/env python3
# schedule_ratio.py
#
# Usage:
#   python schedule_ratio.py jobs.txt
#
# Input format:
#   [number_of_jobs]
#   [w1] [l1]
#   [w2] [l2]
#   ...
#
# Output:
#   Single integer: sum of weighted completion times for the ratio-based greedy schedule.

import sys
from typing import List, Tuple

def read_jobs(path: str) -> List[Tuple[int, int]]:
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    n = int(lines[0])  # declared number of jobs
    jobs: List[Tuple[int, int]] = []
    for line in lines[1:]:
        w_str, l_str = line.split()
        jobs.append((int(w_str), int(l_str)))
    if len(jobs) != n:
        # Just a warning; the file may still be consistent.
        # print(f"Warning: declared {n} jobs but found {len(jobs)}", file=sys.stderr)
        pass
    return jobs

def sum_weighted_completion_times(jobs: List[Tuple[int, int]]) -> int:
    """
    jobs: list of (weight, length)
    Order by weight/length ratio decreasing.
    """
    jobs_sorted = sorted(jobs, key=lambda wl: wl[0] / wl[1], reverse=True)

    time = 0
    total = 0
    for w, l in jobs_sorted:
        time += l
        total += w * time
    return total

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python schedule_ratio.py <jobs.txt>")
    #     sys.exit(1)
    path = "./jobs.txt"
    jobs = read_jobs(path=path)
    ans = sum_weighted_completion_times(jobs)
    print(ans)

if __name__ == "__main__":
    main()
