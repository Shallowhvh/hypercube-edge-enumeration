#!/usr/bin/env python3
# Adapted for release from the Anthropic Claude technical review.
"""Independent A333418 check: explicit signed-permutation class representatives,
explicit induced edge permutations, exact Burnside sums (full row, no symmetry assumed)."""
import argparse
from contextlib import nullcontext
from pathlib import Path
from collections import Counter
from itertools import permutations, combinations
from math import factorial, comb
from multiprocessing import Pool


def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0:
        yield (); return
    for p in range(min(n, mx), 0, -1):
        for rest in parts(n - p, p):
            yield (p,) + rest


def bipartitions(n):
    for s in range(n + 1):
        for a in parts(s):
            for b in parts(n - s):
                yield a, b


def edge_list(n):
    return [(base, d) for d in range(n) for base in range(1 << n) if not base >> d & 1]


def induced(n, vmap, cmap, idx, E):
    out = []
    for base, d in E:
        nd = cmap[d]
        nb = vmap[base] & ~(1 << nd)
        out.append(idx[(nb, nd)])
    return out


def cycle_type(perm):
    seen = [False] * len(perm); c = Counter()
    for s in range(len(perm)):
        if seen[s]: continue
        L = 0; p = s
        while not seen[p]:
            seen[p] = True; p = perm[p]; L += 1
        c[L] += 1
    return c


def rep_maps(n, pos, neg):
    """Signed permutation: coordinate cycles, one flipped bit per negative cycle."""
    cmap = list(range(n)); flip = 0; c = 0
    for L, sgn in [(L, 0) for L in pos] + [(L, 1) for L in neg]:
        cyc = list(range(c, c + L))
        for i in range(L): cmap[cyc[i]] = cyc[(i + 1) % L]
        if sgn: flip |= 1 << cyc[0]
        c += L
    vmap = []
    for v in range(1 << n):
        w = 0
        for i in range(n):
            if v >> i & 1: w |= 1 << cmap[i]
        vmap.append(w ^ flip)
    return vmap, cmap


def class_size(n, pos, neg):
    den = 1
    for P in (pos, neg):
        for L, b in Counter(P).items(): den *= (2 * L) ** b * factorial(b)
    q, r = divmod((1 << n) * factorial(n), den); assert r == 0
    return q


def poly(args):
    spec, m = args
    spec = sorted(spec.items(), key=lambda t: -t[1])
    cyc = sum(c for _, c in spec)
    W = cyc + 2  # slot bits > log2(sum of coefficients)=cyc
    L0, c0 = spec[0]
    P = 0
    for j in range(c0 + 1):
        P |= comb(c0, j) << (j * L0 * W)
    for L, c in spec[1:]:
        Q = 0
        for j in range(c + 1):
            Q += comb(c, j) * (P << (j * L * W))
        P = Q
    mask = (1 << W) - 1
    return [(P >> (k * W)) & mask for k in range(m + 1)]


def row(n, pool):
    E = edge_list(n); m = len(E); assert m == n << (n - 1)
    idx = {e: i for i, e in enumerate(E)}
    G = (1 << n) * factorial(n)
    specs = Counter(); ncls = 0; tot = 0
    for pos, neg in bipartitions(n):
        vmap, cmap = rep_maps(n, pos, neg)
        ct = cycle_type(induced(n, vmap, cmap, idx, E))
        assert sum(L * c for L, c in ct.items()) == m
        w = class_size(n, pos, neg)
        specs[frozenset(ct.items())] += w; ncls += 1; tot += w
    assert tot == G, "class sizes"
    items = list(specs.items())
    tasks = [(dict(signature), m) for signature, _ in items]
    polys = map(poly, tasks) if pool is None else pool.imap(poly, tasks)
    num = [0] * (m + 1)
    for (s, w), p in zip(items, polys):
        for k, v in enumerate(p): num[k] += w * v
    out = []
    for k, x in enumerate(num):
        q, r = divmod(x, G); assert r == 0, (n, k); out.append(q)
    return out, ncls, len(items)


def full_group_burnside(n):
    """No class reduction: every one of 2^n n! elements, explicit cycles."""
    E = edge_list(n); m = len(E); idx = {e: i for i, e in enumerate(E)}
    num = [0] * (m + 1)
    for perm in permutations(range(n)):
        for flip in range(1 << n):
            vmap = []
            for v in range(1 << n):
                w = 0
                for i in range(n):
                    if v >> i & 1: w |= 1 << perm[i]
                vmap.append(w ^ flip)
            ct = cycle_type(induced(n, vmap, list(perm), idx, E))
            p = [1]
            for L, c in ct.items():
                for _ in range(c):
                    q = p + [0] * L
                    for k in range(len(p)): q[k + L] += p[k]
                    p = q
            for k, v in enumerate(p): num[k] += v
    G = (1 << n) * factorial(n)
    assert all(x % G == 0 for x in num)
    return [x // G for x in num]


def brute_orbits(n, kmax):
    """Canonical-form orbit enumeration under the full group, ranks <= kmax."""
    E = edge_list(n); m = len(E); idx = {e: i for i, e in enumerate(E)}
    gs = []
    for perm in permutations(range(n)):
        for flip in range(1 << n):
            vmap = []
            for v in range(1 << n):
                w = 0
                for i in range(n):
                    if v >> i & 1: w |= 1 << perm[i]
                vmap.append(w ^ flip)
            gs.append(induced(n, vmap, list(perm), idx, E))
    res = []
    for k in range(kmax + 1):
        canon = set()
        for S in combinations(range(m), k):
            canon.add(min(tuple(sorted(g[e] for e in S)) for g in gs))
        res.append(len(canon))
    return res


def read_bfile(path):
    values = []
    with path.open(encoding="ascii") as source:
        for line in source:
            if line.strip() and not line.startswith("#"):
                index, value = map(int, line.split())
                require(index == len(values) + 1, f"Index gap in {path}")
                values.append(value)
    return values


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, choices=range(1, 11), default=5)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--include-four-edge-orbits", action="store_true",
                        help="Also enumerate coloring orbits of ranks 0–4 for n=4.")
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive")
    if args.include_four_edge_orbits and args.max_n < 4:
        parser.error("--include-four-edge-orbits requires --max-n of at least 4")

    data = read_bfile(root / "b333418.txt")
    reference = read_bfile(root / "sources" / "A333418.txt")
    sums = read_bfile(root / "sources" / "A333444.txt")
    require(len(data) == 9227 and data[:28] == reference, "Unexpected dataset or OEIS prefix")
    examples = {}
    for line in (root / "sources" / "A333418-examples.txt").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            dimension, *values = map(int, line.split())
            examples[dimension] = values
    context = Pool(args.workers) if args.workers > 1 else nullcontext()
    start = 0

    with context as pool:
        for n in range(1, args.max_n + 1):
            values, classes, spectra = row(n, pool)
            m = n << (n - 1)
            require(values == data[start:start + m + 1], f"Coefficient mismatch for n={n}")
            require(n + 1 + (n - 2) * 2 ** (n - 1) == start + 1, f"Bad index for n={n}")
            require(values == values[::-1], f"Palindrome failure for n={n}")
            require(all(values[k] <= values[k + 1] for k in range(m // 2)),
                    f"Unimodality failure for n={n}")
            if n <= len(sums):
                require(sum(values) == sums[n - 1], f"OEIS A333444 mismatch for n={n}")
            if n >= 2:
                require(values[2] == 2 * (n - 1), f"Two-edge formula mismatch for n={n}")
            if n in examples:
                require(values[:len(examples[n])] == examples[n], f"OEIS example mismatch for n={n}")
            if n <= 5:
                require(full_group_burnside(n) == values, f"Full-group mismatch for n={n}")
            if n <= 3:
                require(brute_orbits(n, m) == values, f"Canonical orbit mismatch for n={n}")
            if n == 4 and args.include_four_edge_orbits:
                require(brute_orbits(n, 4) == values[:5], "Canonical orbit mismatch for n=4")
            print(f"n={n}: {m + 1} coefficients, {classes} signed types, {spectra} spectra", flush=True)
            start += m + 1
    print(f"Technical audit matched {start} coefficients.")


if __name__ == "__main__":
    main()
