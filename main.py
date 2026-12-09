"""Shortest Path Blitz — fastest exact solver.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out.
For each query (s, t): the least total weight of a directed path from s to t,
or -1 when t is unreachable. Exact integers (paths can exceed 2**53).

Method: Dijkstra (heapq) once per distinct source, with early exit as soon
as every target asked from that source is settled, and answers cached per
(s, t) pair so repeated queries cost nothing. Adjacency is stored in flat
CSR arrays for a tight relaxation loop; distances use a lazy stamp array so
starting a new source costs O(1) instead of an O(N) reset.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("SPB_INPUT_DIR", "/input")
    out_dir = os.environ.get("SPB_OUTPUT_DIR", "/output")

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return
    case_id = in_name[:-3]

    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # ---- Build CSR adjacency: head[u]..head[u+1] indexes edges out of u ----
    outdeg = [0] * n
    idx = 3
    for _ in range(m):
        outdeg[nums[idx]] += 1
        idx += 3
    head = [0] * (n + 1)
    total = 0
    for i in range(n):
        head[i] = total
        total += outdeg[i]
    head[n] = total
    to = [0] * m
    w = [0] * m
    cur = head[:n]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        p = cur[u]
        cur[u] = p + 1
        to[p] = nums[idx + 1]
        w[p] = nums[idx + 2]
        idx += 3

    # ---- Group queries by source, deduplicated by (s, t) ----
    ans = [-1] * q
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: (qi,)}
        else:
            prev = d.get(t)
            if prev is None:
                d[t] = (qi,)
            else:
                d[t] = prev + (qi,)

    dist = [0] * n
    stamp = [0] * n
    mark = 0

    for s, targets in by_src.items():
        mark += 1
        # Fast path: the only question from this source is s -> s.
        if len(targets) == 1 and s in targets:
            for qi in targets[s]:
                ans[qi] = 0
            continue
        dist[s] = 0
        stamp[s] = mark
        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            d, u = heappop(heap)
            if d != dist[u] or stamp[u] != mark:
                continue
            hit = targets.get(u)
            if hit is not None:
                for qi in hit:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            start = head[u]
            end = head[u + 1]
            for i in range(start, end):
                v = to[i]
                nd = d + w[i]
                if stamp[v] != mark:
                    stamp[v] = mark
                    dist[v] = nd
                    heappush(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
