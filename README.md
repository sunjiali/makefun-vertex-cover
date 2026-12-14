# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/sunjiali/makefun-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/sunjiali/makefun-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover size for a batch of up to 64 undirected graphs
(N <= 40), pure Python standard library, least CPU wins.

## How it works

Minimum vertex cover = N - maximum independent set, and a maximum
independent set in G is a maximum clique in the complement of G. The core
search is Tomita's MCQ branch and bound (greedy colouring bound) on the
complement, with adjacency as Python int bitmasks. Before searching, each
connected component gets cheap exact reductions: isolated vertices and
leaves are taken into the independent set, and bipartite components are
solved exactly by Koenig's theorem (minimum cover = maximum matching).

## I/O

Grading mode: reads the batch from `/input/<id>.in`, writes one integer
per graph to `/output/<id>.out`. Input format: line 1 is `T`, then per
graph a line `N M` followed by `M` lines `u v`.

Local sample check (stdin fallback when no `/input/*.in` exists):

```sh
printf '3\n5 5\n0 1\n1 2\n2 3\n3 4\n4 0\n4 6\n0 1\n0 2\n0 3\n1 2\n1 3\n2 3\n4 3\n0 1\n1 2\n2 3\n' | python3 main.py
# 3
# 3
# 2
```

## License

MIT, see [LICENSE](LICENSE).
