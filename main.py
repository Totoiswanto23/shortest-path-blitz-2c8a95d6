#!/usr/bin/env python3
"""Shortest Path Blitz — grouped Dijkstra, one search per distinct source.

Answers single-source shortest path queries on a directed graph with
non-negative integer edge weights. Nodes are numbered 0 to N-1.

Input (one case):
    N M Q
    M lines: u v w   (directed edge u -> v of weight w)
    Q lines: s t     (query)

Output: one line per query, the least total weight from s to t, or -1
when t is unreachable from s. s == t answers 0.

How it runs:
  - Grading: reads the case from /input/<id>.in (the only file in
    /input) and writes the answers to /output/<id>.out. Standard input
    is closed and standard output is not read there.
  - Local use: when no /input/*.in file exists, reads stdin and writes
    stdout, so `python3 main.py < case.in` works for testing.

Speed notes:
  - Queries are grouped by source: one Dijkstra run per distinct
    source, never one per query.
  - Each run stops as soon as every target asked from that source is
    settled (early stop).
  - Distance/seen arrays are reused across sources with an integer
    stamp, so a run never pays an O(N) reset.
  - Exact Python integers throughout: answers can pass 2**53.
"""

import os
import sys
from glob import glob
from heapq import heappush, heappop


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))

    ans = [-1] * q
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[qi] = 0
        else:
            lst = by_src.get(s)
            if lst is None:
                by_src[s] = [(t, qi)]
            else:
                lst.append((t, qi))

    if by_src:
        dist = [0] * n
        seen = [0] * n
        stamp = 0
        push = heappush
        pop = heappop
        adj_l = adj
        dist_l = dist
        seen_l = seen
        for s, qlist in by_src.items():
            stamp += 1
            targets = {}
            for t, qi in qlist:
                lst = targets.get(t)
                if lst is None:
                    targets[t] = [qi]
                else:
                    lst.append(qi)
            remaining = len(targets)
            tget = targets.get
            dist_l[s] = 0
            seen_l[s] = stamp
            heap = [(0, s)]
            while heap:
                d, u = pop(heap)
                if d != dist_l[u]:
                    continue
                tg = tget(u)
                if tg is not None:
                    for qi in tg:
                        ans[qi] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj_l[u]:
                    nd = d + w
                    if seen_l[v] != stamp or nd < dist_l[v]:
                        seen_l[v] = stamp
                        dist_l[v] = nd
                        push(heap, (nd, v))

    if q == 0:
        return ""
    return "\n".join(map(str, ans)) + "\n"


def main() -> None:
    in_files = sorted(glob("/input/*.in"))
    if in_files:
        path = in_files[0]
        with open(path, "rb") as f:
            data = f.read()
        out = solve(data)
        name = os.path.basename(path)
        stem = name[:-3] if name.endswith(".in") else name
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "w") as f:
            f.write(out)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
