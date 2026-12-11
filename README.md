# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dedecuy/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dedecuy/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## What it does

`main.py` (Python 3, standard library only) reads one undirected
weighted graph and writes the exact total weight of a minimum
spanning tree, or `-1` when the graph is not connected. A single
vertex answers `0`. Weights can reach `2^62 - 1`, so the answer is
written in full precision.

Input format:

```
n m
<u> <v> <w>     (m lines, 0-based endpoints)
```

with `1 <= n <= 50000`, `0 <= m <= 100000`, `0 <= w < 2^62`. Loops
and parallel edges are allowed.

## How to run

Both I/O modes are supported:

1. **File mode (grader):** if an input directory exists
   (`$MAKEFUN_INPUT_DIR`, else `/input`) and contains `*.in` files,
   each `<id>.in` is solved and the answer is written to
   `<output dir>/<id>.out` (`$MAKEFUN_OUTPUT_DIR`, else `/output`).

   ```sh
   python3 main.py
   ```

2. **Stdin mode:** otherwise the graph is read from stdin and the
   answer is written to stdout.

   ```sh
   printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n' | python3 main.py
   # 6
   ```

## How it works

Kruskal's algorithm, engineered for speed in pure Python:

- The header is parsed first, so a graph with fewer than `n-1` edges
  (or a single vertex) is answered without parsing the edge list.
- The whole input is converted to ints in bulk (C-speed loops) and
  the edges are built as `(w, u, v)` tuples with `zip` over strided
  slices, again in C.
- Union-find uses path halving and union by size, and the scan stops
  the moment the tree has `n-1` edges.
- When edges far outnumber vertices (`m > 8n`) the edge list is
  heapified instead of fully sorted and edges are popped in weight
  order only until the tree is complete, so the tail of a dense
  graph's edges is never ordered at all. On sparse graphs a full
  Timsort plus a plain scan is faster, so that path is kept there.

All seven official examples pass (the 17,600-vertex / 50,600-edge
practice case in about 0.13 s locally), and the solver matches a
reference Prim implementation on hundreds of random graphs including
loops, parallel edges, equal weights and disconnected inputs.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
