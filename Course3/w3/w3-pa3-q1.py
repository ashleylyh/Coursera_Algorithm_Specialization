#!/usr/bin/env python3
# huffman_max_codeword_length.py
#
# Usage:
#   python huffman_max_codeword_length.py weights.txt
#
# File format:
#   [number_of_symbols]
#   [w1]
#   [w2]
#   ...
#
# Output:
#   Single integer: maximum codeword length of the Huffman code.

import sys
import heapq

def read_weights(path: str):
    with open(path, "r", encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    n = int(lines[0])
    # Some files may include commas; strip them if present
    weights = [int(ln.replace(",", "")) for ln in lines[1:1+n]]
    if len(weights) != n:
        raise ValueError(f"Expected {n} weights, got {len(weights)}")
    return weights

def huffman_depths_max_only(weights):
    """
    Track (weight, max_depth, min_depth) per subtree in a min-heap.
    For leaves: max_depth = min_depth = 0.
    On merge:   new_max = max(d1, d2) + 1
                new_min = min(d1, d2) + 1
    Returns (max_codeword_len, min_codeword_len).
    """
    heap = [(w, 0, 0) for w in weights]
    if not heap:
        return 0, 0
    if len(heap) == 1:
        # Only one symbol -> codeword length 0 by convention
        return 0, 0

    heapq.heapify(heap)
    while len(heap) > 1:
        w1, max1, min1 = heapq.heappop(heap)
        w2, max2, min2 = heapq.heappop(heap)
        w = w1 + w2
        new_max = max(max1, max2) + 1
        new_min = min(min1, min2) + 1
        heapq.heappush(heap, (w, new_max, new_min))

    _, max_depth, min_depth = heap[0]
    return max_depth, min_depth

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python huffman_max_codeword_length.py <weights.txt>")
    #     sys.exit(1)
    path = "./huffman.txt"
    weights = read_weights(path)
    max_len, min_len = huffman_depths_max_only(weights)
    print(max_len)
    print(min_len)

if __name__ == "__main__":
    main()
