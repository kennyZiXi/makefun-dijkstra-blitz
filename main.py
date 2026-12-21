"""Dijkstra Blitz entry: exact shortest path from node 0 to node n-1.

Reads the test's graphs from the only .in file in /input (falling back to
stdin when run locally) and writes one answer line per graph to the
matching .out file in /output (falling back to stdout). All weights are
positive integers, so plain Dijkstra with a binary heap is exact; no
floating point is used anywhere.
"""

import os
import sys
from heapq import heappop, heappush

INF = 10 ** 30


def solve(data):
    nums = list(map(int, data.split()))
    pos = 0
    graphs = nums[0]
    pos = 1
    answers = []
    for _ in range(graphs):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        target = n - 1
        if n == 1:
            # start is target; just swallow the edges
            pos += 3 * m
            answers.append("0")
            continue
        adj = [[] for _ in range(n)]
        # the graph's edges sit in one contiguous block of the token list;
        # strided C-level slices plus zip replace three Python index reads
        # per edge in the build loop
        block = nums[pos:pos + 3 * m]
        pos += 3 * m
        for u, v, w in zip(block[0::3], block[1::3], block[2::3]):
            # a self-loop, an edge into the start, or an edge out of the
            # target can never belong to a shortest 0 -> target path
            if u == v or v == 0 or u == target:
                continue
            adj[u].append((v, w))
        dist = [INF] * n
        dist[0] = 0
        heap = [(0, 0)]
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u == target:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        best = dist[target]
        answers.append(str(best) if best != INF else "-1")
    return "\n".join(answers) + "\n"


def main():
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        if names:
            stem = names[0][:-3]
            with open("/input/" + names[0], "rb") as fh:
                data = fh.read()
            text = solve(data)
            os.makedirs("/output", exist_ok=True)
            with open("/output/" + stem + ".out", "w") as fh:
                fh.write(text)
            return
    sys.stdout.write(solve(sys.stdin.buffer.read()))


main()
