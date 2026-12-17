
"""Exact arithmetic smoke test for the graph part of Note 24; no BV claim."""
from collections import deque
from fractions import Fraction as Q
from itertools import combinations, product


def norm(f, lengths):
    return sum(abs(x) * w for x, w in zip(f, lengths, strict=True))


def div(f, edges, n):
    b = [Q(0)] * n
    for x, (i, j) in zip(f, edges, strict=True):
        b[i] -= x
        b[j] += x
    return b


def detour(edges, n, omit):
    u, v = edges[omit]
    ds, que = {u: 0}, deque([u])
    while que:
        a = que.popleft()
        for k, (b, c) in enumerate(edges):
            if k == omit:
                continue
            new = c if a == b else b if a == c else None
            if new is not None and new not in ds:
                ds[new] = ds[a] + 1
                que.append(new)
    return ds.get(v)


checked = 0
cycle_sizes = (3, 4, 5, 6, 7)
for n in cycle_sizes:
    edges = [(i, (i+1) % n) for i in range(n)]
    g = [tuple(Q(x) for x in a) for a in product((1, 2, 5), repeat=n)]
    for ls in g:
        L = sum(ls)
        if 2 * max(ls) >= L:
            continue
        K = [ell / (L-2*ell) for ell in ls]
        p = [k / sum(K) for k in K]
        R = 1 + 1 / sum(K)
        # P = I - 1 p^T is the random path-deletion linear routing projection.
        P = [[int(i == j) - p[j] for i in range(n)] for j in range(n)]
        assert sum(P[j][j] for j in range(n)) == n - 1
        assert all(sum(P[j][i] for j in range(n)) == 0 for i in range(n))
        for j, f in enumerate(P):
            h = (int(i == j) for i in range(n))
            assert div(f, edges, n) == div(h, edges, n)
            assert norm(f, ls) == R * ls[j]
            assert ls[j] + (L-2*ls[j])*abs(f[(j+1) % n]) == R * ls[j]
        checked += 1

# Unit-length fixed star/path-derived tree routing for several cyclic graphs.
examples = (
    (4, [(0,1),(1,2),(2,3),(3,0)]),
    (5, [(i,j) for i,j in combinations(range(5),2)]),
    (6, [(i,j) for i in range(3) for j in range(3,6)]),
    (7, [(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,6),(6,3)]),
)
for n, edges in examples:
    M = len(edges)
    adj = [[] for _ in range(n)]
    seen = {0}
    todo = deque([0])
    while todo:
        a = todo.popleft()
        for k,(u,v) in enumerate(edges):
            b = v if a == u else u if a == v else None
            if b is not None and b not in seen:
                seen.add(b)
                todo.append(b)
                adj[a].append((b,k,1 if a == u else -1))
                adj[b].append((a,k,1 if b == u else -1))

    def flow(u, v, prev=-1):
        if u == v:
            return {}
        for b,k,s in adj[u]:
            if b == prev:
                continue
            sub = flow(b, v, u)
            if sub is not None:
                return sub | {k:s}
        return None

    P = [flow(i,j) for i,j in edges]
    assert sum(p.get(k,0) for k,p in enumerate(P)) == n-1
    g = min(d+1 for k in range(M) if (d:=detour(edges,n,k)) is not None)
    for k,p in enumerate(P):
        d = detour(edges,n,k)
        if d is None:
            assert p.get(k,0) == 1
        else:
            assert len(p) >= abs(p.get(k,0)) + d*abs(1-p.get(k,0))
    assert Q(max(map(len,P))) >= 1 + Q((g-2)*(M-n+1), M)

print(f'PASS: {checked} positive geodesic cycle weight vectors; {len(examples)} exact graph trace/detour checks')
