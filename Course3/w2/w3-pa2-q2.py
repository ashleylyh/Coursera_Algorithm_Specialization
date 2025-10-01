#!/usr/bin/env python3
# hamming_clustering_spacing_ge_3.py
#
# Usage:
#   python hamming_clustering_spacing_ge_3.py nodes.txt
#
# Input format:
#   [#nodes] [#bits]
#   <b1 ... bB>
#   <b1 ... bB>
#   ...
#
# Output:
#   Single integer: the largest k such that there is a k-clustering with spacing ≥ 3.
#
# Approach:
#   - Treat each label as an integer.
#   - DSU over unique labels.
#   - For each label x, union with any y in the set such that Hamming(x, y) ∈ {0, 1, 2}.
#     (Generate y by flipping 0/1/2 bit positions and checking membership in a dict.)
#   - Answer = number of DSU components.

import sys
from itertools import combinations

class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1
        self.count -= 1
        return True

def bits_to_int(bits):
    """Convert list/iterable of '0'/'1' (or ints 0/1) to an integer."""
    x = 0
    for b in bits:
        x = (x << 1) | (1 if b in ('1', 1) else 0)
    return x

def read_labels_as_ints(path):
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline().strip().split()
        if len(first) < 2:
            raise ValueError("First line must be: [#nodes] [#bits]")
        # We won't rely on the declared node count beyond sanity.
        _, bitlen = map(int, first[:2])

        labels = []
        for line in f:
            s = line.strip()
            if not s:
                continue
            parts = s.split()
            if len(parts) != bitlen:
                # Some files may have extra spacing; still enforce the count.
                # If your file has commas, remove them beforehand.
                pass
            labels.append(bits_to_int(parts))
    return labels, bitlen

def make_masks(bitlen):
    """Return masks for Hamming distance 1 and 2 (no need for 0; that's itself)."""
    one_bit = [(1 << i) for i in range(bitlen)]
    two_bit = []
    for i, j in combinations(range(bitlen), 2):
        two_bit.append((1 << i) | (1 << j))
    return one_bit, two_bit

def hamming_clustering_k(path):
    labels, B = read_labels_as_ints(path)

    # Map each unique label to an index
    label_to_idx = {}
    uniq = []
    for x in labels:
        if x not in label_to_idx:
            label_to_idx[x] = len(uniq)
            uniq.append(x)

    dsu = DSU(len(uniq))
    one_bit, two_bit = make_masks(B)

    # Union duplicates (Hamming distance 0) implicitly by mapping to same index;
    # nothing to do here since duplicates share the same index.

    # For each label, try neighbors at Hamming distance 1 and 2
    # To avoid redundant work, we can union only if neighbor index exists
    # (hash lookup is O(1)).
    for i, x in enumerate(uniq):
        # distance 1
        for m in one_bit:
            y = x ^ m
            j = label_to_idx.get(y)
            if j is not None:
                dsu.union(i, j)
        # distance 2
        for m in two_bit:
            y = x ^ m
            j = label_to_idx.get(y)
            if j is not None:
                dsu.union(i, j)

    # The answer is the number of components: largest k with spacing ≥ 3
    return dsu.count

def main():
    # if len(sys.argv) != 2:
    #     print("Usage: python hamming_clustering_spacing_ge_3.py <nodes.txt>")
    #     sys.exit(1)
    # path = sys.argv[1]
    path = "./clustering_big.txt"
    k = hamming_clustering_k(path)
    print(k)

if __name__ == "__main__":
    main()
