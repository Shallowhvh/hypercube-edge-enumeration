# Unimodality and Exact Enumeration of Hypercube Edge Colorings: A Computational Extension of OEIS A333418

**Shallowhvh**

## Abstract

OEIS A333418 counts orbits of $k$-edge subsets of the $n$-cube under its full isometry group. Its listed unimodality conjecture is a direct application of the Livingstone–Wagner theorem on subset orbits. Complementation gives rank symmetry. We give a proof using the standard Boolean-lattice inclusion operators and implement exact enumeration using signed permutation types and fixed-edge counts. The resulting dataset contains all 9,227 coefficients through dimension 10. The companion b-file contains the first 4,106 coefficients, through dimension 9.

## 1. Edge-subset orbits

Let $E_n$ be the edge set of the $n$-cube, and put $m=|E_n|=n2^{n-1}$. Write $G_n$ for the isometry group of the cube. Its elements act on the binary vertices as $v\mapsto a+\pi v$ over $\mathbb F_2$, where $a$ is a bit vector and $\pi$ permutes the coordinates. A bit flip in coordinate $i$ is the Euclidean reflection $x_i\mapsto1-x_i$ on $[0,1]^n$. Every isometry fixing the zero vertex permutes the $n$ unit neighbors, and these vertices together with zero determine the isometry. Hence $|G_n|=2^nn!$. The set of red edges determines a coloring, so $T(n,k)$ is the number of $G_n$-orbits on the $k$-subsets of $E_n$. [OEIS A333418](https://oeis.org/A333418)

## 2. Unimodality

Livingstone and Wagner show that for a permutation group on an $m$-element set, the number of orbits on $r$-subsets is at least the number on $(r-1)$-subsets for $2\le r$ and $2r\le m$. Apply their theorem with $r=k+1$ to the image of $G_n$ acting on $E_n$. The boundary $k=0$ follows because the edge action is transitive and the empty set is unique. Complementing the red set commutes with every cube isometry and gives a bijection between the orbits at ranks $k$ and $m-k$. Thus

```math
T(n,k)\le T(n,k+1)\quad(0\le k\lt m/2),
\qquad T(n,k)=T(n,m-k).
```

When $m$ is odd, the inequality between the two central ranks is equality by complementation. Stanley’s quotient-poset result also applies directly to the Boolean lattice of edge subsets. [Livingstone–Wagner, Theorem 1](https://doi.org/10.1007/BF01112361) · [Stanley (1982), Corollary 9.5](https://doi.org/10.1016/0097-3165(82)90017-6)

### Inclusion-operator proof

Let $V_k$ be the real inner-product space with the $k$-subsets of $E_n$ as an orthonormal basis. Let $U_k$ send a basis subset to the sum of its one-element extensions and let $D_k$ send it to the sum of its one-element deletions. At the boundary use the zero operator when the target rank is outside $0,\ldots,m$. Then $U_k^{\ast}=D_{k+1}$. In $D_{k+1}U_k-U_{k-1}D_k$, the terms that exchange one member with one nonmember cancel and the diagonal coefficient is $m-2k$. Consequently,

```math
\|U_k v\|^2=\|D_k v\|^2+(m-2k)\|v\|^2.
```

This identity makes $U_k$ injective for $k\lt m/2$. The operator commutes with the group action, so the injection restricts to the invariant spaces. Each invariant space has a basis of orbit sums. Its dimension is therefore the required orbit count. This is the standard Boolean-lattice up/down proof developed by Stanley. Kantor gives the corresponding full-rank result for subset-inclusion matrices. [Stanley, Chapter 4](https://doi.org/10.1007/978-3-319-77173-1_4) · [Stanley, Chapter 5](https://doi.org/10.1007/978-3-319-77173-1_5) · [Kantor (1972)](https://doi.org/10.1007/BF01113923)

## 3. Exact enumeration

A red set fixed by $g\in G_n$ is a union of full cycles of the induced edge permutation. If $c_\ell(g)$ is the number of its cycles of length $\ell$, each such cycle contributes a factor $1+x^\ell$, according to whether it is blue or red. Burnside’s lemma at each rank yields

```math
\sum_{k=0}^{m}T(n,k)x^k
=\frac{1}{2^n n!}\sum_{g\in G_n}\prod_{\ell\ge1}(1+x^\ell)^{c_\ell(g)}.
```

At $x=1$ this is the unrestricted total in A333444. [OEIS A333444](https://oeis.org/A333444)

Following Chen, we group signed permutations by their positive and negative coordinate cycles. A type with $b_{\ell,\epsilon}$ cycles of length $\ell$ and flip parity $\epsilon$ has multiplicity

```math
\frac{2^n n!}{\prod_{\ell,\epsilon}(2\ell)^{b_{\ell,\epsilon}}b_{\ell,\epsilon}!}.
```

Indeed, count ordinary coordinate permutations by their cycle lengths, choose which equal-length cycles have each parity, and observe that a block of length $\ell$ has $2^{\ell-1}$ flip vectors of either prescribed parity. Flips within a block with the same parity differ by a conjugation by a bit translation. [Chen (1993)](https://doi.org/10.1137/0406028)

For a power $g^d$, a coordinate cycle of length $\ell$ splits into $h=\gcd(\ell,d)$ cycles, each with parity $\epsilon d/h$ modulo two. A fixed edge must point along a singleton coordinate cycle of that power. Every other coordinate cycle must have even parity. If the power has $q$ coordinate cycles, there are $2^{q-1}$ fixed edges per permissible direction, since the bits along each of the other cycles are determined by one free bit. Writing $F(d)$ for the total fixed edges, we recover the edge-cycle lengths from $F(d)=\sum_{\ell\mid d}\ell c_\ell(g)$ by solving in increasing divisor order. The resulting grouped polynomials are accumulated with exact integer coefficients. [Detailed derivation](PROOF.md)

## 4. Data and verification

The GitHub dataset contains the complete rows in dimensions 1–10. Its index is $n+k+1+(n-2)2^{n-1}$. The shorter b-file contains exactly the complete rows through dimension 9. Its largest term has 684 digits. The dimension-10 row has terms up to 1,530 digits. [Full dataset](b333418.txt) · [OEIS-format b-file](oeis/b333418.txt) · [OEIS b-file guidance](https://oeis.org/SubmitB.html)

The main implementations agree at every rank. One computes edge cycles from fixed powers and the other constructs explicit edge permutations and uses packed-integer polynomial arithmetic. Both use the signed-type reduction. Full-group Burnside checks through dimension 5 and explicit small-dimensional orbit enumeration supplement the coefficient comparison. The sums agree with the nine published totals in A333444. The dimension-10 sum is supported by the coefficient checks. [Reproduction](README.md) · [Technical verification](review/README.md)

The computation reproduces all 28 terms of the A333418 b-file and its example prefixes in dimensions 5 and 6. The release extends that tabulation. Prior computations include joriki’s dimension-4 cycle-index calculation and Marko Riedel’s published dimension-6 index and general Maple implementation. [Release scope](DISCOVERY.md) · [References and prior computations](SOURCES.md) · [AI-assistance disclosure](AI_ASSISTANCE.md)
