"""Exact minimum vertex cover size for a batch of small graphs.

Minimum vertex cover = n - maximum independent set, and a maximum
independent set in G is a maximum clique in the complement of G.
Core search: Tomita's MCQ branch and bound (greedy colouring bound)
on the complement, adjacency as Python int bitmasks.

Cheap exact reductions run first, per connected component:
  * isolated vertex: belongs to some maximum independent set;
  * leaf v with neighbour u: some maximum independent set contains v,
    so take v and drop both v and u;
  * bipartite component: by Koenig's theorem the minimum vertex
    cover equals a maximum matching, found by augmenting paths.

I/O contract (competition kit): grading runs this once per test case,
reading the batch from the only file in /input/<id>.in and writing one
integer per line to /output/<id>.out; stdin is closed there.  When no
/input/*.in file exists (local sample check), fall back to stdin->stdout.
"""
import os
import sys

sys.setrecursionlimit(10000)


def max_clique_size(cadj, mask):
    """Size of a maximum clique in the graph given by bitmask adjacency."""
    best = 0

    def expand(p, depth):
        nonlocal best
        # Greedy colouring of p: verts[i] gets colour colors[i]; colours
        # are non-decreasing, so depth + colors[i] bounds any clique
        # extending the current one through verts[i] or earlier ones.
        verts = []
        colors = []
        va = verts.append
        ca = colors.append
        rest = p
        color = 0
        while rest:
            color += 1
            avail = rest
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                va(v)
                ca(color)
                rest &= ~lsb
                avail &= ~lsb
                avail &= ~cadj[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = verts[i]
            new_p = p & cadj[v]
            if new_p:
                expand(new_p, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            p &= ~(1 << v)

    expand(mask, 0)
    return best


def bipartite_mis_size(adj, mask):
    """MIS size if the induced subgraph is bipartite, else None.

    Koenig: min vertex cover = max matching, so MIS = |V| - matching.
    """
    color = {}
    left = []
    rest = mask
    while rest:
        start = (rest & -rest).bit_length() - 1
        color[start] = 0
        stack = [start]
        while stack:
            v = stack.pop()
            rest &= ~(1 << v)
            if color[v] == 0:
                left.append(v)
            nb = adj[v] & mask
            while nb:
                lsb = nb & -nb
                u = lsb.bit_length() - 1
                nb ^= lsb
                c = color.get(u)
                if c is None:
                    color[u] = color[v] ^ 1
                    stack.append(u)
                elif c == color[v]:
                    return None
    match_to = {}  # right vertex -> left vertex

    def augment(v, seen):
        nb = adj[v] & mask
        while nb:
            lsb = nb & -nb
            u = lsb.bit_length() - 1
            nb ^= lsb
            if u in seen:
                continue
            seen.add(u)
            if u not in match_to or augment(match_to[u], seen):
                match_to[u] = v
                return True
        return False

    matching = 0
    for v in left:
        if augment(v, set()):
            matching += 1
    return mask.bit_count() - matching


def mis_size(adj, cadj, mask):
    """Size of a maximum independent set in the induced subgraph on mask."""
    add = 0
    # Leaf / isolated reductions.
    while True:
        mm = mask
        acted = False
        while mm:
            lsb = mm & -mm
            v = lsb.bit_length() - 1
            mm ^= lsb
            nb = adj[v] & mask
            d = nb.bit_count()
            if d == 0:
                add += 1
                mask &= ~lsb
                acted = True
            elif d == 1:
                add += 1
                mask &= ~(lsb | nb)
                acted = True
                break
        if not acted:
            break
    if not mask:
        return add
    # Split into connected components; MIS sizes add up.
    comps = []
    seen = 0
    mm = mask
    while mm:
        lsb = mm & -mm
        stack = [lsb.bit_length() - 1]
        seen |= lsb
        comp = 0
        while stack:
            v = stack.pop()
            comp |= 1 << v
            nb = adj[v] & mask & ~seen
            while nb:
                b = nb & -nb
                u = b.bit_length() - 1
                nb ^= b
                seen |= b
                stack.append(u)
        comps.append(comp)
        mm &= ~comp
    if len(comps) > 1:
        return add + sum(mis_size(adj, cadj, c) for c in comps)
    bip = bipartite_mis_size(adj, mask)
    if bip is not None:
        return add + bip
    return add + max_clique_size(cadj, mask)


def min_vertex_cover(n, adj):
    if n == 0:
        return 0
    full = (1 << n) - 1
    cadj = [full & ~adj[v] & ~(1 << v) for v in range(n)]
    return n - mis_size(adj, cadj, full)


def solve_text(text):
    data = list(map(int, text.split()))
    if not data:
        return ""
    t = data[0]
    i = 1
    out = []
    for _ in range(t):
        if i + 1 >= len(data):
            break
        n, m = data[i], data[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u, v = data[i], data[i + 1]
            i += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(min_vertex_cover(n, adj)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    inputs = []
    try:
        inputs = sorted(
            os.path.join("/input", name)
            for name in os.listdir("/input")
            if name.endswith(".in")
        )
    except OSError:
        inputs = []
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path, "r") as fh:
                result = solve_text(fh.read())
            base = os.path.basename(path)[:-3]  # strip ".in"
            with open(os.path.join("/output", base + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
