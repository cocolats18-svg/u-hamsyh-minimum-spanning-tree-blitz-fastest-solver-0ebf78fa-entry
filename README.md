# Minimum Spanning Tree Blitz

Fast minimum spanning tree solver in pure Python 3.13 (standard library only).

Reads the graph from `/input/<id>.in` and writes the total weight of the
minimum spanning tree — or `-1` when the graph is disconnected — to
`/output/<id>.out`. Kruskal's algorithm with edges sorted by weight and an
iterative union-find (path halving + union by size); the whole input is read
as bytes and parsed with `map(int, data.split())` for speed.

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/cocolats18-svg/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/cocolats18-svg/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
