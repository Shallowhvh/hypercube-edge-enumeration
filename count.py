#!/usr/bin/env python3
"""Exact A333418 rows from signed cycle types and fixed edges of powers."""

import argparse
from collections import Counter
from functools import lru_cache
from math import factorial, gcd, isqrt, lcm


@lru_cache(maxsize=None)
def partitions(n, least=1):
    if not n:
        return ((),)
    return tuple((i,) + tail for i in range(least, n + 1)
                 for tail in partitions(n - i, i))


def signed_types(n):
    for negative_size in range(n + 1):
        for positive in partitions(n - negative_size):
            for negative in partitions(negative_size):
                yield positive, negative


def class_size(n, positive, negative):
    centralizer = 1
    for parts in (positive, negative):
        for length, count in Counter(parts).items():
            centralizer *= (2 * length) ** count * factorial(count)
    weight, remainder = divmod((1 << n) * factorial(n), centralizer)
    if remainder:
        raise ArithmeticError("Nonintegral class size")
    return weight


def fixed_edges(blocks, power):
    cycles = directions = bad_cycles = removable = 0
    for length, negative in blocks:
        split = gcd(length, power)
        cycles += split
        odd = negative and (power // split) % 2
        if odd:
            bad_cycles += split
            if length == 1:
                removable += 1
        if split == length:
            directions += length
    if bad_cycles == 0:
        return directions * (1 << (cycles - 1))
    if bad_cycles == 1:
        return removable * (1 << (cycles - 1))
    return 0


def spectrum(positive, negative, m):
    blocks = [(length, False) for length in positive]
    blocks += [(length, True) for length in negative]
    order = lcm(*positive, *(2 * length for length in negative))
    small = [d for d in range(1, isqrt(order) + 1) if order % d == 0]
    divisors = sorted(set(small + [order // d for d in small]))
    counts = {}
    for d in divisors:
        new = fixed_edges(blocks, d)
        new -= sum(length * count for length, count in counts.items()
                   if d % length == 0)
        count, remainder = divmod(new, d)
        if count < 0 or remainder:
            raise ArithmeticError("Invalid edge spectrum")
        if count:
            counts[d] = count
    if sum(length * count for length, count in counts.items()) != m:
        raise ArithmeticError("Edge spectrum has the wrong size")
    return tuple(counts.items())


def binomial_terms(length, count, limit):
    coefficient = 1
    for j in range(min(count, limit // length) + 1):
        yield j * length, coefficient
        coefficient = coefficient * (count - j) // (j + 1)


def coefficients(signature, limit):
    # Start with the factor with the largest multiplicity.
    factors = sorted(signature, key=lambda pair: -pair[1])
    terms = list(binomial_terms(*factors[0], limit))
    for length, count in factors[1:]:
        result = [0] * (min(limit, terms[-1][0] + length * count) + 1)
        for shift, factor in binomial_terms(length, count, limit):
            for degree, coefficient in terms:
                if degree + shift >= len(result):
                    break
                result[degree + shift] += coefficient * factor
        terms = [(degree, value) for degree, value in enumerate(result) if value]
    return terms


def row(n):
    m = n << (n - 1)
    weights = Counter()
    group_order = (1 << n) * factorial(n)
    for positive, negative in signed_types(n):
        weights[spectrum(positive, negative, m)] += class_size(n, positive, negative)
    if sum(weights.values()) != group_order:
        raise ArithmeticError("Class sizes do not sum to the group order")

    half = [0] * (m // 2 + 1)
    for signature, weight in weights.items():
        for k, value in coefficients(signature, m // 2):
            half[k] += weight * value
    for k, numerator in enumerate(half):
        half[k], remainder = divmod(numerator, group_order)
        if remainder:
            raise ArithmeticError(f"Nonintegral Burnside average at ({n}, {k})")
    mirror = half if m % 2 else half[:-1]
    return half + mirror[::-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=10)
    parser.add_argument("--format", choices=("bfile", "rows"), default="bfile")
    args = parser.parse_args()
    if not 1 <= args.max_n <= 10:
        parser.error("--max-n must lie in 1..10")
    index = 1
    for n in range(1, args.max_n + 1):
        values = row(n)
        if args.format == "rows":
            print(n, *values)
        else:
            for value in values:
                print(index, value)
                index += 1


if __name__ == "__main__":
    main()
