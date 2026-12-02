#!/usr/bin/env python3
"""Compare explicit and fixed-power spectra for each signed type."""

# Adapted for release from the Anthropic Claude technical review.
from pathlib import Path
import subprocess
import sys

import indep


def main():
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root))
    import count

    total = 0
    for n in range(1, 11):
        edges = indep.edge_list(n)
        index = {edge: i for i, edge in enumerate(edges)}
        checked = 0
        for positive, negative in indep.bipartitions(n):
            vertex_map, coordinate_map = indep.rep_maps(n, positive, negative)
            induced = indep.induced(n, vertex_map, coordinate_map, index, edges)
            explicit = dict(indep.cycle_type(induced))
            fixed_power = dict(count.spectrum(positive, negative, len(edges)))
            if explicit != fixed_power:
                raise ValueError(f"Spectrum mismatch for {(n, positive, negative)}")
            if indep.class_size(n, positive, negative) != count.class_size(n, positive, negative):
                raise ValueError(f"Class size mismatch for {(n, positive, negative)}")
            checked += 1
        print(f"n={n}: {checked} signed types agree")
        total += checked

    output = subprocess.check_output(
        [sys.executable, str(root / "count.py"), "--max-n", "9"], timeout=120
    )
    submission = (root / "oeis" / "b333418.txt").read_bytes()
    full = (root / "b333418.txt").read_bytes()
    if output != submission or not full.startswith(submission):
        raise ValueError("Generated OEIS subset differs from the supplied data")
    print(f"{total} signed types agree. Generated 4,106-term OEIS file matches the full prefix.")


if __name__ == "__main__":
    main()
