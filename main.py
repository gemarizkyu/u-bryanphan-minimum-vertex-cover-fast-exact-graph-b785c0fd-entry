# SPDX-License-Identifier: MIT
"""Exact minimum vertex cover sizes for a batch of undirected graphs.

Reads the only file in /input and writes one answer per graph to the
matching file in /output.  A minimum vertex cover is the complement of a
maximum independent set, so each graph is solved as a maximum clique
problem on its complement graph with a Tomita-style branch and bound:
greedy colouring of the candidate set bounds every branch, a min-degree
greedy independent set seeds the incumbent, and vertices of degree at
most one are taken into the independent set up front (always safe).
All graph state lives in Python integer bitmasks.
"""

import os


def max_independent(adj, n):
    """Size of a maximum independent set of the graph given by bitmasks."""
    cand = (1 << n) - 1
    taken = 0
    degree_sum = 0
    for mask in adj:
        degree_sum += mask.bit_count()
    if degree_sum <= 24 * n:
        while True:
            rest = cand
            found = -1
            while rest:
                lsb = rest & -rest
                v = lsb.bit_length() - 1
                rest ^= lsb
                if (adj[v] & cand).bit_count() <= 1:
                    found = v
                    break
            if found < 0:
                break
            taken += 1
            cand &= ~(adj[found] | (1 << found))
        if not cand:
            return taken
    verts = []
    rest = cand
    while rest:
        lsb = rest & -rest
        verts.append(lsb.bit_length() - 1)
        rest ^= lsb
    verts.sort(key=lambda v: (adj[v] & cand).bit_count())
    k = len(verts)
    pos = [0] * n
    for i, v in enumerate(verts):
        pos[v] = i
    full = (1 << k) - 1
    core = [0] * k
    comp = [0] * k
    for i, v in enumerate(verts):
        rest = adj[v] & cand
        mask = 0
        while rest:
            lsb = rest & -rest
            u = lsb.bit_length() - 1
            rest ^= lsb
            mask |= 1 << pos[u]
        core[i] = mask
        comp[i] = full & ~mask & ~(1 << i)
    # Greedy independent set, always taking a vertex of least degree.
    rest = full
    best = 0
    while rest:
        scan = rest
        pick = -1
        pick_degree = 99
        while scan:
            lsb = scan & -scan
            v = lsb.bit_length() - 1
            scan ^= lsb
            d = (core[v] & rest).bit_count()
            if d < pick_degree:
                pick_degree = d
                pick = v
        best += 1
        rest &= ~(core[pick] | (1 << pick))

    def expand(candidates, depth, comp=comp):
        nonlocal best
        order = []
        colours = []
        rest = candidates
        colour = 0
        while rest:
            colour += 1
            scan = rest
            while scan:
                lsb = scan & -scan
                v = lsb.bit_length() - 1
                order.append(v)
                colours.append(colour)
                rest ^= lsb
                scan ^= lsb
                scan &= ~comp[v]
        for i in range(len(order) - 1, -1, -1):
            if depth + colours[i] <= best:
                return
            v = order[i]
            nxt = candidates & comp[v]
            if nxt:
                expand(nxt, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            candidates ^= 1 << v

    expand(full, 0)
    return taken + best


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        numbers = list(map(int, handle.read().split()))
    answers = []
    idx = 1
    for _ in range(numbers[0]):
        n = numbers[idx]
        m = numbers[idx + 1]
        idx += 2
        adj = [0] * n
        for _ in range(m):
            u = numbers[idx]
            v = numbers[idx + 1]
            idx += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(n - max_independent(adj, n)))
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
