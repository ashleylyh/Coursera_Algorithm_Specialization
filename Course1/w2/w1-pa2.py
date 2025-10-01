#!/usr/bin/env python3
# invert_count.py

from typing import List, Tuple
import sys

def merge_count(left: List[int], right: List[int]) -> Tuple[List[int], int]:
    """Merge two sorted lists and count split inversions."""
    i = j = 0
    merged = []
    inv = 0
    nl, nr = len(left), len(right)

    while i < nl and j < nr:
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
            # All remaining elements in left (from i onward) are > right[j-1]
            inv += nl - i

    if i < nl:
        merged.extend(left[i:])
    if j < nr:
        merged.extend(right[j:])

    return merged, inv

def sort_count(a: List[int]) -> Tuple[List[int], int]:
    """Return (sorted array, inversion count) via divide-and-conquer."""
    n = len(a)
    if n <= 1:
        return a, 0
    mid = n // 2
    left_sorted, left_inv = sort_count(a[:mid])
    right_sorted, right_inv = sort_count(a[mid:])
    merged, split_inv = merge_count(left_sorted, right_sorted)
    return merged, left_inv + right_inv + split_inv

def count_inversions_from_file(path: str) -> int:
    """Read integers (one per line) and count inversions."""
    # Read efficiently; strip blank lines; convert to int
    with open(path, "r", encoding="utf-8") as f:
        arr = [int(line) for line in f if line.strip()]

    # Optional sanity checks (uncomment if desired)
    # if len(arr) != 100000:
    #     print(f"Warning: expected 100000 numbers, found {len(arr)}", file=sys.stderr)
    # if len(set(arr)) != len(arr):
    #     print("Warning: duplicates detected", file=sys.stderr)

    _, inv = sort_count(arr)
    return inv

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python invert_count.py <path_to_input_file>")
    #     sys.exit(1)
    path = './IntegerArray.txt'
    inv = count_inversions_from_file(path)
    print(inv)

if __name__ == "__main__":
    main()
