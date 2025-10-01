#!/usr/bin/env python3
# quicksort_comparisons_first_pivot.py

import sys
from typing import List

def partition_first(A: List[int], l: int, r: int) -> int:
    """
    Partition A[l:r] using the first element as pivot (lecture style).
    Returns the final index of the pivot.
    Lecture partition (a.k.a. Lomuto variant with pivot at A[l]):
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

def quicksort_count(A: List[int], l: int, r: int) -> int:
    """
    Sort A[l:r] in-place and return the total number of comparisons.
    Count rule: each recursive call on subarray length m contributes (m-1) = (r-l-1) comparisons.
    """
    n = r - l
    if n <= 1:
        return 0

    # Add comparisons for this call
    comparisons = n - 1

    # Partition using the first element as pivot
    p = partition_first(A, l, r)

    # Recurse on left and right
    comparisons += quicksort_count(A, l, p)
    comparisons += quicksort_count(A, p + 1, r)
    return comparisons

def read_integers(path: str) -> List[int]:
    with open(path, "r", encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python quicksort_comparisons_first_pivot.py <path_to_input_file>")
    #     sys.exit(1)
    path = './Quicksort.txt'
    arr = read_integers(path)
    # Work on a copy if you want to preserve the original
    A = arr[:]
    total_comparisons = quicksort_count(A, 0, len(A))
    print(total_comparisons)

if __name__ == "__main__":
    main()
