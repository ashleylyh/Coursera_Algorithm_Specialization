#!/usr/bin/env python3
import sys
from collections import defaultdict, deque

# Node indexing:
# For variable i in [1..n]:
#   idx(x_i)  = 2*(i-1)
#   idx(~x_i) = 2*(i-1) ^ 1
def lit_to_node(lit: int) -> int:
    v = abs(lit) - 1
    is_neg = 1 if lit < 0 else 0
    return (v << 1) ^ is_neg

def neg(node: int) -> int:
    return node ^ 1

def read_2sat_file(path: str):
    with open(path, "r", encoding="utf-8") as f:
        # read first non-empty line for n
        for line in f:
            line = line.strip()
            if line:
                n = int(line.split()[0])
                break
        clauses = []
        for line in f:
            line = line.strip()
            if not line:
                continue
            a_str, b_str = line.split()[:2]
            clauses.append((int(a_str), int(b_str)))
    return n, clauses

def build_implication_graph(n: int, clauses):
    m = 2 * n
    g = [[] for _ in range(m)]
    gr = [[] for _ in range(m)]  # reverse graph
    for a, b in clauses:
        a_node = lit_to_node(a)
        b_node = lit_to_node(b)
        na, nb = neg(a_node), neg(b_node)
        # (~a -> b), (~b -> a)
        g[na].append(b_node)
        g[nb].append(a_node)
        gr[b_node].append(na)
        gr[a_node].append(nb)
    return g, gr

def kosaraju_scc(g, gr):
    n = len(g)
    order = []
    seen = [False]*n

    # 1st pass on reverse graph: compute finishing order (iterative)
    for s in range(n):
        if seen[s]: continue
        stack = [(s, 0)]
        while stack:
            v, it = stack.pop()
            if it == 0:
                if seen[v]: 
                    continue
                seen[v] = True
                stack.append((v, 1))
                for w in gr[v]:
                    if not seen[w]:
                        stack.append((w, 0))
            else:
                order.append(v)

    # 2nd pass on original graph: assign components (iterative)
    comp = [-1]*n
    cid = 0
    for s in reversed(order):
        if comp[s] != -1: 
            continue
        stack = [s]
        comp[s] = cid
        while stack:
            v = stack.pop()
            for w in g[v]:
                if comp[w] == -1:
                    comp[w] = cid
                    stack.append(w)
        cid += 1
    return comp

def is_satisfiable(n: int, clauses) -> bool:
    g, gr = build_implication_graph(n, clauses)
    comp = kosaraju_scc(g, gr)
    # check x and ~x not in same component
    for i in range(n):
        if comp[2*i] == comp[2*i ^ 1]:
            return False
    return True

def main(argv=None):
    argv = argv or sys.argv[1:]
    # if len(argv) != 6:
    #     print("Usage: python two_sat_scc.py <inst1> <inst2> <inst3> <inst4> <inst5> <inst6>")
    #     sys.exit(1)
    path1 = "2sat1.txt"
    path2 = "2sat2.txt"
    path3 = "2sat3.txt"
    path4 = "2sat4.txt"
    path5 = "2sat5.txt"
    path6 = "2sat6.txt"
    if not argv:
        argv = [path1, path2, path3, path4, path5, path6]
    bits = []
    for path in argv:
        n, clauses = read_2sat_file(path)
        sat = is_satisfiable(n, clauses)
        bits.append('1' if sat else '0')
        # Optional per-file line:
        # print(f"{path}: {'SAT' if sat else 'UNSAT'}")

    print(''.join(bits))

if __name__ == "__main__":
    main()
