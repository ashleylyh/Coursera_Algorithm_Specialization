#!/usr/bin/env python3
import math
import sys
from typing import List, Tuple

def read_points_id_xy(path: str) -> List[Tuple[float, float]]:
    """
    Read format:
      First line: N
      Next N lines: id x y
    Returns: [(x, y), ...] in the order of input lines (ignoring id)
    """
    pts = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                n = int(line.split()[0])
                break
        for _ in range(n):
            line = f.readline()
            while line and not line.strip():
                line = f.readline()
            if not line:
                raise ValueError(f"File ended before reading {n} city records")
            parts = line.strip().split()
            if len(parts) < 3:
                raise ValueError(f"format error: {line}")
            x, y = float(parts[-2]), float(parts[-1])
            pts.append((x, y))
    if len(pts) != n:
        raise ValueError(f"Expected {n} cities, got {len(pts)}")
    return pts

def squared_dist(a: Tuple[float, float], b: Tuple[float, float]) -> float:
    dx, dy = a[0]-b[0], a[1]-b[1]
    return dx*dx + dy*dy

def euclid(a: Tuple[float, float], b: Tuple[float, float]) -> float:
    return math.hypot(a[0]-b[0], a[1]-b[1])

def nearest_neighbor_length(points: List[Tuple[float, float]]) -> float:
    n = len(points)
    if n <= 1:
        return 0.0
    visited = [False]*n
    cur = 0  # Start from the first city
    visited[cur] = True
    total = 0.0

    for _ in range(n-1):
        best_idx = None
        best_sd = None
        pc = points[cur]
        for j in range(n):
            if not visited[j]:
                sd = squared_dist(pc, points[j])
                if best_sd is None or sd < best_sd:
                    best_sd = sd
                    best_idx = j
        total += euclid(points[cur], points[best_idx])
        cur = best_idx
        visited[cur] = True

    total += euclid(points[cur], points[0]) 
    return total

def main():
    # if len(sys.argv) < 2:
    #     sys.exit(1)
    path = "./nn.txt"
    pts = read_points_id_xy(path)
    length = nearest_neighbor_length(pts)
    print(int(math.floor(length)))

if __name__ == "__main__":
    main()
