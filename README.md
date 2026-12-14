# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hioraeriska/mst-blitz-v3b-20261214/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hioraeriska/mst-blitz-v3b-20261214/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver in Python 3.13 (standard library only).
Reads one graph from `/input/<id>.in` and writes the exact MST total weight,
or `-1` when disconnected, to `/output/<id>.out`.

Approach: degree-0 early exit, loop filtering, packed-integer Kruskal with
negative-size union-find, counting-sort buckets for small weights, and a
sample-threshold filter-Kruskal with heap fallback for dense graphs.
Weights up to 2^62 and answers beyond 2^63 are handled exactly.
