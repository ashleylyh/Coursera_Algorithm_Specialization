#!/usr/bin/env python3
# quicksort_comparisons_median_of_three.py

import sys
from typing import List, Tuple

def partition_first(A: List[int], l: int, r: int) -> int:
    """
    Partition A[l:r] using the first element as pivot (lecture/Lomuto style).
    Returns final pivot index.
    """
    pivot = A[l]
    i = l + 1
    for j in range(l + 1, r):
        if A[j] < pivot:
            A[i], A[j] = A[j], A[i]
            i += 1
    A[l], A[i - 1] = A[i - 1], A[l]
    return i - 1

def middle_index(l: int, r: int) -> int:
    """
    Middle index per assignment:
      n = r - l
      if n odd: l + n//2
      if n even (n = 2k): l + (k - 1)
    """
    n = r - l
    if n % 2 == 1:      # odd
        return l + n // 2
    else:               # even, n = 2k -> kth element => index l + (k - 1)
        return l + (n // 2 - 1)

def median_of_three_index(A: List[int], l: int, r: int) -> int:
    """
    Return index of the median among A[l], A[m], A[r-1],
    where m is defined by the assignment’s middle rule.
    """
    m = middle_index(l, r)
    candidates: List[Tuple[int, int]] = [(A[l], l), (A[m], m), (A[r - 1], r - 1)]
    candidates.sort(key=lambda x: x[0])  # sort by value
    return candidates[1][1]  # index of median element

def quicksort_count_median(A: List[int], l: int, r: int) -> int:
    """
    Count comparisons using median-of-three pivot rule.
    Do NOT count comparisons used to find the median-of-three (per instructions).
    """
    n = r - l
    if n <= 1:
        return 0

    # Add comparisons for this call
    comparisons = n - 1

    # Choose median-of-three pivot; swap into A[l]
    pidx = median_of_three_index(A, l, r)
    A[l], A[pidx] = A[pidx], A[l]

    # Partition and recurse
    p = partition_first(A, l, r)
    comparisons += quicksort_count_median(A, l, p)
    comparisons += quicksort_count_median(A, p + 1, r)
    return comparisons

def read_integers(path: str) -> List[int]:
    with open(path, "r", encoding="utf-8") as f:
        return [int(line) for line in f if line.strip()]

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python quicksort_comparisons_median_of_three.py <path_to_input_file>")
    #     sys.exit(1)
    path = './Quicksort.txt'
    arr = read_integers(path)
    A = arr[:]  # work on a copy
    total = quicksort_count_median(A, 0, len(A))
    print(total)

if __name__ == "__main__":
    main()
