#!/usr/bin/env python3
# mwis_path.py
#
# Usage:
#   python mwis_path.py weights.txt
#
# File format:
#   [number_of_vertices]
#   [w1]
#   [w2]
#   ...
#
# Output:
#   8-bit string for vertices [1,2,3,4,17,117,517,997], where bit=1 if in MWIS.

import sys

QUERY_VERTICES = [1, 2, 3, 4, 17, 117, 517, 997]

def read_weights(path: str):
    with open(path, "r", encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    n = int(lines[0])
    # Some datasets include commas — strip them safely
    w = [0] * (n + 1)  # 1-based
    for i in range(1, n + 1):
        w[i] = int(lines[i].replace(",", ""))
    return n, w

def mwis_path(weights):
    """
    Return A DP table for path MWIS where:
      A[i] = max weight of an MWIS on first i vertices.
    """
    n = len(weights) - 1  # 1-based
    if n == 0:
        return [0]
    A = [0] * (n + 1)
    A[1] = weights[1]
    for i in range(2, n + 1):
        A[i] = max(A[i - 1], A[i - 2] + weights[i])
    return A

def reconstruct_mwis(A, weights):
    """
    Reconstruct the chosen vertices (as a boolean set) from DP table A.
    Returns a set of indices that are in the MWIS.
    """
    n = len(weights) - 1
    S = set()
    i = n
    while i >= 1:
        if i == 1:
            if A[i] > 0:
                S.add(1)
            break
        # If taking vertex i gives better (or equal) value than skipping, it’s in
        if A[i - 1] <= A[i - 2] + weights[i]:
            S.add(i)
            i -= 2
        else:
            i -= 1
    return S

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python mwis_path.py <weights.txt>")
    #     sys.exit(1)
    path = "./mwis.txt"
    n, w = read_weights(path)
    A = mwis_path(w)
    chosen = reconstruct_mwis(A, w)

    bits = []
    for v in QUERY_VERTICES:
        # If the query index exceeds n, treat as 0 (not present)
        bits.append('1' if (1 <= v <= n and v in chosen) else '0')
    print("".join(bits))

if __name__ == "__main__":
    main()
