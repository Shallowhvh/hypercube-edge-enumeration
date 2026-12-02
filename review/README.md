# Technical verification

Anthropic Claude independently implemented an exact coefficient calculation for an AI-assisted technical review. Its review run reported agreement at all 9,227 ranks through dimension 10. It also checked full-group Burnside counts through dimension 5, performed canonical-form orbit enumeration at small ranks, and compared the fixed-power spectra and class sizes against explicit edge permutations. [AI-assistance disclosure](../AI_ASSISTANCE.md)

- [indep.py](indep.py) is the portable version of Claude’s independent counter. It defaults to dimensions 1–5, including full-group Burnside and canonical-form enumeration through dimension 3. Use the optional flags below for the full coefficient comparison and the additional dimension-4 orbit enumeration.
- [xcheck.py](xcheck.py) compares all signed types through dimension 10, as well as the dimension-9 b-file prefix. It invokes the main counter only through dimension 9.

Run these commands from the repository root with Python 3.9 or later.

~~~sh
python3 -B review/xcheck.py
python3 -B review/indep.py
~~~

The full auxiliary run costs more than the main verification. Use this command if you need to reproduce Claude’s full coefficient calculation. Adjust the number of workers for your machine.

~~~sh
python3 - <<'PY'
import subprocess
import sys

subprocess.run(
    [sys.executable, "-B", "review/indep.py", "--max-n", "10",
     "--workers", "4", "--include-four-edge-orbits"],
    check=True, timeout=600,
)
PY
~~~
