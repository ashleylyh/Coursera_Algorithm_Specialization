#!/usr/bin/env python3
# quicksort_comparisons_last_pivot.py

import sys
from typing import List

def partition_first(A: List[int], l: int, r: int) -> int:
    """
    Lecture partition on A[l:r] with pivot at A[l] (Lomuto-style, as in videos).
      pivot = A[l]
      i = l + 1
      for j in l+1..r-1:
          if A[j] < pivot:
              swap A[i], A[j]; i += 1
      swap A[l], A[i-1]
      return i-1
    """
    pivot = A[l]
    i = l + 1
    for j in range(l + 1, r):
        if A[j] < pivot:
            A[i], A[j] = A[j], A[i]
            i += 1
    A[l], A[i - 1] = A[i - 1], A[l]
    return i - 1

def quicksort_count_last_pivot(A: List[int], l: int, r: int) -> int:
    """
    Count comparisons when always using the LAST element of A[l:r] as pivot,
    implemented by swapping it into A[l] just before partition (per lectures).
    """
    n = r - l
    if n <= 1:
        return 0

    # Add comparisons for this call (m-1 where m = n)
    comparisons = n - 1

    # Move last element to the front to reuse the lecture partition
    A[l], A[r - 1] = A[r - 1], A[l]

    # Partition (now using the element that was originally last)
    p = partition_first(A, l, r)

    # Recurse on left and right parts
    comparisons += quicksort_count_last_pivot(A, l, p)
    comparisons += quicksort_count_last_pivot(A, p + 1, r)
    return comparisons

def read_integers(path: str) -> List[int]:
    with open(path, "r", encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python quicksort_comparisons_last_pivot.py <path_to_input_file>")
    #     sys.exit(1)
    path = './Quicksort.txt'
    arr = read_integers(path)
    A = arr[:]  # work on a copy
    total_comparisons = quicksort_count_last_pivot(A, 0, len(A))
    print(total_comparisons)

if __name__ == "__main__":
    main()
