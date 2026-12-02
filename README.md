# Operation Hypercube

The unimodality conjecture in OEIS A333418 follows by applying the Livingstone–Wagner theorem to the action of the hypercube’s isometry group on its edges. This project records that application and extends the exact table through dimension 10. [Paper](PAPER.md) · [Detailed proofs](PROOF.md) · [Sources](SOURCES.md)

| Dataset | Dimensions | Coefficients | Largest term |
|---|---:|---:|---:|
| [Complete dataset](b333418.txt) | 1–10 | 9,227 | 1,530 digits |
| [OEIS-format b-file](oeis/b333418.txt) | 1–9 | 4,106 | 684 digits |

The OEIS-format file is a byte-for-byte prefix of the complete dataset. It ends at the last complete row before terms exceed the roughly 1,000-digit guideline. The [format notes](oeis/README.md) describe which complete rows are included. [SHA-256 checksums](SHA256SUMS) identify both files. [OEIS b-file guidance](https://oeis.org/SubmitB.html)

## Reproduce the checks

Run from the repository root with Python 3.9 or newer. Both counters use the standard library and exact integers. This command regenerates the 4,106-term file, checks it against the complete dataset, and independently verifies its coefficients. Change the first-line argument from 9 to 10 for a full reproduction. Each process has its own timeout, 120 seconds for dimension 9 and 240 seconds for dimension 10.

~~~sh
python3 - 9 <<'PY'
import subprocess
import sys
from pathlib import Path

dimension = int(sys.argv[1])
files = {9: "oeis/b333418.txt", 10: "b333418.txt"}
if dimension not in files:
    raise SystemExit("Choose dimension 9 or 10")

timeout = 120 if dimension == 9 else 240
path = files[dimension]
expected = Path(path).read_bytes()
generated = subprocess.check_output(
    [sys.executable, "count.py", "--max-n", str(dimension)], timeout=timeout,
)
if generated != expected:
    raise SystemExit(f"Regenerated output differs from {path}")
if not Path("b333418.txt").read_bytes().startswith(Path(files[9]).read_bytes()):
    raise SystemExit("OEIS subset differs from the full dataset prefix")
subprocess.run(
    [sys.executable, "verify.py", "--max-n", str(dimension), "--bfile", path],
    check=True, timeout=timeout,
)
PY
~~~

- [count.py](count.py) recovers edge cycles from fixed-edge counts of powers and expands the grouped binomial factors exactly.
- [verify.py](verify.py) walks explicit edge permutations and uses packed-integer arithmetic to check every coefficient. It checks the published terms and examples, the A333444 totals through dimension 9, and explicit coloring orbits through dimension 3. Both implementations use the signed-type reduction.
- The [AI-assisted technical verification](review/README.md) adds full-group Burnside counts through dimension 5, class-by-class spectrum comparisons through dimension 10, and an independently authored coefficient counter.

## Indexing and prior work

Each line gives a one-based index and coefficient. The rows are ordered by increasing dimension and then by increasing number $k$ of red edges. The index of $T(n,k)$ is

```math
1+k+\sum_{j=1}^{n-1}(j2^{j-1}+1)=n+k+1+(n-2)2^{n-1}.
```

For example, index 28 is $T(4,7)$ and index 29 is $T(4,8)$. The [findings and scope](DISCOVERY.md) compare the extended data with the published record.

## Citation and reuse

See [CITATION.cff](CITATION.cff) for citation metadata and [AI_ASSISTANCE.md](AI_ASSISTANCE.md) for the assistance disclosure. The project code and original documentation use the [MIT License](LICENSE). The OEIS snapshots and both datasets use [CC BY-SA 4.0](DATA_LICENSE.md) with attribution to The On-Line Encyclopedia of Integer Sequences. [OEIS](https://oeis.org/)

[Archival metadata](ARCHIVAL.md) describes the v1.0.0 deposit and file-level licenses.
