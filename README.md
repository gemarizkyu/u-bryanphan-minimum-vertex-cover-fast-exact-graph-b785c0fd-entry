# u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd-entry

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/gemarizkyu/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/gemarizkyu/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for a batch of up to 64 undirected graphs
of up to 40 vertices, in pure Python (standard library only). A minimum
vertex cover is the complement of a maximum independent set, so `main.py`
solves each graph as a maximum clique on its complement graph with a
Tomita-style branch and bound over integer bitmasks: greedy colouring bounds
every branch, a min-degree greedy independent set seeds the incumbent, and
vertices of degree at most one are taken up front. It reads the batch from
the only file in `/input` and writes one integer per graph to the matching
file in `/output`. Repeated edge lines are harmless: adjacency is a bitmask,
so a duplicated edge sets the same bit twice.

## Run it

```sh
python3 -P -s main.py
cat /output/*.out
```

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
