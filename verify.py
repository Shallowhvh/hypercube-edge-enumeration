#!/usr/bin/env python3
"""Independently count explicit edge cycles and verify the generated b-file."""

import argparse
from collections import Counter
from itertools import product
from math import comb, factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def check(condition, message):
    if not condition:
        raise ValueError(message)


def edges(n):
    return [(v, v | (1 << i)) for v in range(1 << n)
            for i in range(n) if not (v & (1 << i))]


def edge_permutation(edge_list, edge_index, vertex_map):
    return [edge_index[tuple(sorted((vertex_map[u], vertex_map[v])))]
            for u, v in edge_list]


def walk_cycles(permutation):
    lengths = Counter()
    visited = bytearray(len(permutation))
    for start, seen in enumerate(visited):
        if seen:
            continue
        point, length = start, 0
        while not visited[point]:
            visited[point] = 1
            length += 1
            point = permutation[point]
        lengths[length] += 1
    return tuple(sorted(lengths.items()))


def coordinate_types(n):
    # Enumerate multiplicity vectors for ordinary coordinate permutations.
    def distributions(left, length):
        if length == 0:
            if left == 0:
                yield ()
            return
        for count in range(left // length + 1):
            for tail in distributions(left - length * count, length - 1):
                yield tail + (count,)

    for multiplicities in distributions(n, n):
        blocks = []
        denominator = 1
        for length, count in enumerate(multiplicities, 1):
            if count:
                denominator *= length ** count * factorial(count)
                blocks.append((length, count))
        yield blocks, factorial(n) // denominator


def spectrum_weights(n, edge_list):
    edge_index = {edge: i for i, edge in enumerate(edge_list)}
    weights = Counter()
    for blocks, coordinate_weight in coordinate_types(n):
        destinations = []
        starts = []
        for length, count in blocks:
            starts.append([])
            for _ in range(count):
                start = len(destinations)
                starts[-1].append(1 << start)
                destinations.extend(range(start + 1, start + length))
                destinations.append(start)
        permuted = [0] * (1 << n)
        for v in range(1, 1 << n):
            bit = v & -v
            permuted[v] = permuted[v ^ bit] | (1 << destinations[bit.bit_length() - 1])

        # For prescribed numbers of odd blocks per length, choose canonical
        # blocks and representative flips. All other choices have equal spectra.
        for odd_counts in product(*(range(len(group) + 1) for group in starts)):
            mask, multiplicity = 0, coordinate_weight
            for group, odd in zip(starts, odd_counts):
                mask |= sum(group[:odd])
                multiplicity *= comb(len(group), odd)
            multiplicity <<= n - sum(map(len, starts))
            vertices = [v ^ mask for v in permuted]
            induced = edge_permutation(edge_list, edge_index, vertices)
            weights[walk_cycles(induced)] += multiplicity
    return weights


def packed_polynomial(signature, m):
    # One byte-aligned slot per coefficient. Its capacity exceeds the sum
    # of all coefficients, so shifts and adds never carry between slots.
    width = sum(count for _, count in signature) // 8 + 1
    length, count = max(signature, key=lambda pair: pair[1])
    seed = bytearray((length * count + 1) * width)
    value = 1
    for j in range(count + 1):
        offset = j * length * width
        seed[offset:offset + width] = value.to_bytes(width, "little")
        value = value * (count - j) // (j + 1)
    packed = int.from_bytes(seed, "little")
    for other_length, other_count in signature:
        if other_length == length:
            continue
        shift = 8 * width * other_length
        for _ in range(other_count):
            packed += packed << shift
    data = memoryview(packed.to_bytes((m + 1) * width, "little"))
    for offset in range(0, len(data), width):
        yield int.from_bytes(data[offset:offset + width], "little")


def independent_row(n):
    edge_list = edges(n)
    m = len(edge_list)
    order = (1 << n) * factorial(n)
    weights = spectrum_weights(n, edge_list)
    check(sum(weights.values()) == order, f"Symmetry multiplicity error in dimension {n}")
    total = [0] * (m + 1)
    for signature, weight in weights.items():
        for k, coefficient in enumerate(packed_polynomial(signature, m)):
            total[k] += weight * coefficient
    for k, numerator in enumerate(total):
        total[k], remainder = divmod(numerator, order)
        check(remainder == 0, f"Nonintegral independent average at ({n}, {k})")
    return total


def explicit_orbits(n):
    edge_list = edges(n)
    edge_index = {edge: i for i, edge in enumerate(edge_list)}
    generators = [[v ^ (1 << i) for v in range(1 << n)] for i in range(n)]
    for i in range(n - 1):
        swap = 3 << i
        generators.append([v ^ swap if bin(v & swap).count("1") == 1 else v
                           for v in range(1 << n)])
    maps = [[1 << j for j in edge_permutation(edge_list, edge_index, vertices)]
            for vertices in generators]
    counts = [0] * (len(edge_list) + 1)
    unseen = set(range(1 << len(edge_list)))
    while unseen:
        start = unseen.pop()
        counts[bin(start).count("1")] += 1
        queue = [start]
        for coloring in queue:
            red = [edge for edge in range(len(edge_list)) if (coloring >> edge) & 1]
            for image_bits in maps:
                image = sum(image_bits[edge] for edge in red)
                if image in unseen:
                    unseen.remove(image)
                    queue.append(image)
    return counts


def read_bfile(path):
    result = []
    for line in path.read_text().splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            index, value = map(int, line.split())
            check(index == len(result) + 1, f"Index error in {path}: {index}")
            result.append(value)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bfile", type=Path, default=ROOT / "b333418.txt")
    parser.add_argument("--max-n", type=int, default=10)
    args = parser.parse_args()
    if not 4 <= args.max_n <= 10:
        parser.error("--max-n must lie in 4..10")
    flat = read_bfile(args.bfile)
    published = read_bfile(ROOT / "sources" / "A333418.txt")
    sums = read_bfile(ROOT / "sources" / "A333444.txt")
    check(flat[:len(published)] == published, "A333418 b-file prefix differs")
    examples = {}
    for line in (ROOT / "sources" / "A333418-examples.txt").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            dimension, *values = map(int, line.split())
            examples[dimension] = values
    start = 0
    for n in range(1, args.max_n + 1):
        m = n * 2 ** (n - 1)
        row = flat[start:start + m + 1]
        other = independent_row(n)
        check(len(row) == m + 1, f"Incomplete row {n}")
        for k, (value, expected) in enumerate(zip(row, other)):
            check(value == expected, f"Mismatch at ({n}, {k}): {value} != {expected}")
        check(row == row[::-1], f"Nonpalindromic row {n}")
        check(all(a <= b for a, b in zip(row[:m // 2], row[1:m // 2 + 1])),
              f"Nonunimodal row {n}")
        if n <= len(sums):
            check(sum(row) == sums[n - 1], f"A333444 row sum mismatch at {n}")
        if n >= 2:
            check(row[2] == 2 * (n - 1), f"Two-edge formula mismatch at {n}")
        if n in examples:
            check(row[:len(examples[n])] == examples[n], f"Example mismatch at {n}")
        if n <= 3:
            check(row == explicit_orbits(n), f"Explicit coloring orbit mismatch at {n}")
        status = " and A333444 sum" if n <= len(sums) else ""
        print(f"n={n}: {m + 1} coefficients verified{status}", flush=True)
        start += m + 1
    check(start == len(flat), "Unexpected extra b-file data")
    print(f"Verified {start} coefficients, including {len(published)} published b-file terms.")


if __name__ == "__main__":
    main()
