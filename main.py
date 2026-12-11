"""Minimum Spanning Tree Blitz -- fastest exact MST solver.

Reads one undirected weighted graph:
    n m
    m lines of "u v w"   (0-based endpoints, 0 <= w < 2**62)
and writes one integer: the exact total weight of a minimum spanning
tree, or -1 when the graph is not connected. A single vertex answers 0.

Dual mode:
  * If an input directory exists (MAKEFUN_INPUT_DIR, else /input) and
    contains .in files, each <id>.in is solved and the answer is
    written to <output dir>/<id>.out (MAKEFUN_OUTPUT_DIR, else /output).
  * Otherwise stdin is read and the answer goes to stdout.

Strategy for speed (pure standard library):
  * the header is parsed first, so a graph with fewer than n-1 edges
    (or a single vertex) is answered without parsing the edge list;
  * the edge list after the header is converted to ints in bulk
    (C-speed loops) and the edges are built as (w, u, v) tuples with
    zip over strided slices, again in C;
  * Kruskal's algorithm with union-find (path halving, union by size),
    stopping the moment the tree has n-1 edges;
  * when edges far outnumber vertices (m > 8n) the edge list is
    heapified instead of fully sorted and edges are popped in weight
    order only until the tree is complete -- the tail of a dense
    graph's edges is never ordered at all. On sparse graphs a full
    Timsort plus a plain scan is faster, so that path is kept there.
"""

import os
import sys
from heapq import heapify, heappop


def solve_bytes(raw: bytes) -> str:
    nl = raw.find(b"\n")
    head = raw[:nl] if nl >= 0 else raw
    parts = head.split()
    if len(parts) < 2:
        return ""
    n = int(parts[0])
    m = int(parts[1])
    if n <= 1:
        return "0\n"
    need = n - 1
    if m < need:
        return "-1\n"

    nums = list(map(int, raw[nl + 1:].split())) if nl >= 0 else []
    edges = list(zip(nums[2::3], nums[0::3], nums[1::3]))
    del nums

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0

    if m > 8 * n:
        heapify(edges)
        pop = heappop
        while edges:
            w, u, v = pop(edges)
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    return str(total) + "\n"
        return "-1\n"

    edges.sort()
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                return str(total) + "\n"
    return "-1\n"


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(in_dir):
        try:
            names = [name for name in os.listdir(in_dir)
                     if name.endswith(".in")]
        except OSError:
            names = []
        if names:
            os.makedirs(out_dir, exist_ok=True)
            for name in names:
                with open(os.path.join(in_dir, name), "rb") as fh:
                    raw = fh.read()
                result = solve_bytes(raw)
                out_path = os.path.join(out_dir, name[:-3] + ".out")
                with open(out_path, "w") as fh:
                    fh.write(result)
                try:
                    os.chmod(out_path, 0o644)
                except OSError:
                    pass
            return
    sys.stdout.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
