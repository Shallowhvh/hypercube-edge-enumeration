# Findings and scope

The unimodality conjecture recorded in OEIS A333418 follows directly from Livingstone–Wagner’s established theorem on subset orbits. The action on cube edges is an instance of the general result. Stanley’s Boolean-lattice quotient argument gives the same conclusion, and complementing the red edge set proves the palindrome property. The project records this application and extends the explicit coefficient table. [Proof and attribution](PROOF.md) · [A333418](https://oeis.org/A333418)

The complete dataset contains 9,227 coefficients in dimensions 1–10. The fixed-power counter and the explicit edge-cycle counter agree coefficient by coefficient. Both use the same signed-type reduction. The separate AI-assisted technical review reproduced every coefficient and also checked full-group Burnside sums through dimension 5. The published A333444 totals agree through dimension 9. [Reproduction](README.md) · [Technical verification](review/README.md)

## Published and added ranks

| Dimension | Flattened indices | Ranks printed in A333418 | Ranks added to the published b-file |
|---:|---:|---:|---:|
| 1–3 | 1–20 | All | None |
| 4 | 21–53 | 0–7 | 8–32 |
| 5 | 54–134 | 0–4, in the example | 0–80 |
| 6 | 135–327 | 0–3, in the example | 0–192 |
| 7 | 328–776 | None | 0–448 |
| 8 | 777–1801 | None | 0–1024 |
| 9 | 1802–4106 | None | 0–2304 |
| 10 | 4107–9227 | None | 0–5120 |

The 9,199 appended terms include nine ranks already printed in the examples. Complementation also determines the corresponding high ranks from published low ranks. The table compares the release files to the December 1, 2026 OEIS snapshot. [Published b-file](https://oeis.org/A333418/b333418.txt) · [A333418 examples](https://oeis.org/A333418)

The general signed-type method is due to Chen. Prior work includes joriki’s dimension-4 cycle-index calculation and Marko Riedel’s full dimension-6 index, partial dimension-10 index, and Maple implementation. The rank polynomial is obtained from the cycle index by the substitution $a_\ell=1+x^\ell$. This project supplies a reproducible tabulation against the dated OEIS snapshot. [Chen (1993)](https://doi.org/10.1137/0406028) · [joriki](https://math.stackexchange.com/questions/3588391/number-of-2-colorings-of-edges-of-the-n-dimensional-cube#3589254) · [Marko Riedel](https://math.stackexchange.com/questions/3588391/number-of-2-colorings-of-edges-of-the-n-dimensional-cube#3589610)

The full table reaches 1,530 digits per coefficient. The OEIS-format companion retains every complete row through dimension 9 and ends at index 4,106. Its largest term has 684 digits. [Full dataset](b333418.txt) · [OEIS-format b-file notes](oeis/README.md) · [OEIS b-file guidance](https://oeis.org/SubmitB.html)
