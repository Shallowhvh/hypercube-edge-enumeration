# Proofs for OEIS A333418

## Edge colorings as subsets

Represent the vertices of the $n$-cube by $\mathbb F_2^n$. Each edge joins $v$ to $v+e_i$ for a coordinate unit vector $e_i$, and its direction is $i$. There are $m=n2^{n-1}$ edges. The isometries act by $v\mapsto a+\pi v$, where $a\in\mathbb F_2^n$ and $\pi$ permutes the coordinates. In the Euclidean cube $[0,1]^n$, adding a bit in coordinate $i$ corresponds to the reflection $x_i\mapsto 1-x_i$. Thus the maps are distinct Euclidean isometries of the cube. Conversely, after composing a cube symmetry with bit flips to fix the zero vertex, it permutes the $n$ neighboring vertices $e_i$. Those vertices together with zero are affinely independent, so this permutation determines the isometry. Thus the symmetry group $G$ has $2^n n!$ elements.

Write $E$ for the edge set, and $\binom{E}{k}$ for the set of $k$-edge subsets. The red set determines the coloring. Geometric equivalence is exactly membership in the same $G$-orbit, so $T(n,k)=|\binom{E}{k}/G|$. The argument also works in dimension 1, where the action on edges has a kernel.

## Unimodality and symmetry

Livingstone and Wagner, Theorem 1, prove that for a finite permutation group on an $m$-element set, the orbit count on $r$-subsets is at least the count on $(r-1)$-subsets whenever $2\le r$ and $2r\le m$. Apply the theorem to the permutation group induced by $G$ on $E$, with $r=k+1$. For $k=0$, the empty set is a single orbit and the edge action is transitive, so $T(n,0)=T(n,1)=1$. This proves the weak increase up to $\lfloor m/2\rfloor$. Stanley’s quotient-poset result also gives unimodality directly, since the elements of rank $k$ in the quotient Boolean lattice are the edge-subset orbits. [Livingstone and Wagner, Theorem 1](https://doi.org/10.1007/BF01112361) · [Stanley (1982), Corollary 9.5](https://doi.org/10.1016/0097-3165(82)90017-6)

Complementation satisfies $g(E\setminus S)=E\setminus gS$ and is its own inverse. It therefore gives a bijection between the orbits at ranks $k$ and $m-k$. Hence $T(n,k)=T(n,m-k)$, and the weak increase reflects to a weak decrease on the other side. If $m$ is odd, the two central values are equal. In particular $T(n,k)\le T(n,k+1)$ at every integer $k\lt m/2$, including the central step when $m$ is odd.

In coloring language, swapping red and blue pairs up the two sides of the row. To see why the counts grow toward the middle, encode an entire orbit by the sum of its red sets. The inclusion operator adds one red edge in all possible ways. Below the middle, the images of the orbit sums under the inclusion operator are linearly independent, as the next argument shows.

### Standard inclusion-operator proof

The following is the standard Boolean-lattice up/down argument, presented here for the edge action. Stanley develops the operator identity and the restriction to invariant vectors in Chapters 4 and 5. Kantor also records the corresponding full-rank theorem for subset-inclusion matrices. [Stanley, Chapter 4](https://doi.org/10.1007/978-3-319-77173-1_4) · [Stanley, Chapter 5](https://doi.org/10.1007/978-3-319-77173-1_5) · [Kantor (1972)](https://doi.org/10.1007/BF01113923)

Let $V_k$ be the real vector space with the $k$-subsets of $E$ as an orthonormal basis. Define $U_k:V_k\to V_{k+1}$ by adding one element in all possible ways and $D_k:V_k\to V_{k-1}$ by deleting one element in all possible ways. Use zero maps for the ranks outside $0,\dots,m$. Then $D_{k+1}=U_k^{\ast}$ and $U_{k-1}=D_k^{\ast}$. On a basis subset, the off-diagonal terms of $D_{k+1}U_k$ and $U_{k-1}D_k$ both exchange one inside element for one outside element, each with coefficient one. The diagonal coefficients are respectively $m-k$ and $k$. Therefore

```math
 D_{k+1}U_k-U_{k-1}D_k=(m-2k)I.
```

Taking the inner product with $v\in V_k$ gives $\|U_k v\|^2=\|D_k v\|^2+(m-2k)\|v\|^2$. For $k\lt m/2$, this makes $U_k$ injective. Since $U_k$ commutes with every permutation of $E$, it restricts to an injection $V_k^G\to V_{k+1}^G$. The invariant vectors have constant coefficients on each orbit and the orbit sums form a basis. Comparing their dimensions proves the inequality.

## Burnside by rank

A red set is fixed by $g$ exactly when it is a union of whole cycles of the induced edge permutation. A cycle of length $\ell$ independently contributes $1$ when blue and $x^\ell$ when red. Thus the coefficient of $x^k$ in $P_g(x)=\prod_{\ell\ge1}(1+x^\ell)^{c_\ell(g)}$ counts the $k$-edge sets fixed by $g$, with $c_\ell(g)$ the number of $\ell$-cycles.

Count pairs $(g,S)$ with $gS=S$ and $|S|=k$. Summing over $g$ gives $\sum_g[x^k]P_g(x)$. Every orbit contributes $|G|$, because the stabilizer of each member has size $|G|$ divided by the orbit size. Consequently

```math
 \sum_{k=0}^m T(n,k)x^k=\frac1{2^n n!}\sum_{g\in G}P_g(x).
```

At $x=1$, this gives the total count in A333444.

## Signed types and fixed edges of powers

For each coordinate cycle $C$ of $\pi$, define its sign bit as $\epsilon_C=\sum_{i\in C}a_i\bmod 2$. A type specifies $b_{\ell,0}$ positive and $b_{\ell,1}$ negative cycles of each length $\ell$. Conjugating by a bit flip vector $z$ changes the translation by $z+\pi z$. On each coordinate cycle, this map has kernel the constant vectors and image the even-parity vectors. Thus within a coordinate cycle the translation can be replaced by any one with the same parity. Relabeling cycles then shows that each type has a single induced edge spectrum.

Let $t_\ell=b_{\ell,0}+b_{\ell,1}$. There are $n!/\prod_\ell \ell^{t_\ell}t_\ell!$ permutations of the prescribed ordinary type, by ordering all the coordinate labels and dividing by cycle rotations and exchanges of equal-length cycles. For each such permutation there are $\prod_\ell \binom{t_\ell}{b_{\ell,1}}\,2^{(\ell-1)t_\ell}$ translations with the prescribed signs. The weight of a type is therefore

```math
 w=\frac{2^n n!}{\prod_{\ell,\epsilon}(2\ell)^{b_{\ell,\epsilon}}b_{\ell,\epsilon}!}.
```

For the power $g^d$, a coordinate block of size $\ell$ splits into $h=\gcd(\ell,d)$ orbits of the coordinate permutation. Each new orbit has translation parity $\epsilon_C(d/h)\bmod 2$. Indeed, following a coordinate around such an orbit uses $d\ell/h$ consecutive steps of the original block, passing each original coordinate $d/h$ times. The order $L$ of $g$ is the least common multiple of $\ell$ on positive blocks and $2\ell$ on negative blocks.

An edge in direction $i$ is specified by its bits outside $i$. It can be fixed by $g^d$ only when $i$ is a singleton of the power's coordinate permutation. Along each remaining coordinate orbit the fixed-edge equations propagate one chosen bit, with consistency exactly when the translation parity is zero. If there are $q$ coordinate orbits, a permissible direction therefore has $2^{q-1}$ fixed edges. When all parities are even, all singleton directions are permissible. With exactly one odd singleton, only its direction is permissible. In all other cases there are no fixed edges. In the exactly-one-odd-orbit case, an odd singleton must have come from an original block of length one, since splitting a block of length $\ell$ entirely into singletons gives $\ell$ orbits of the same parity.

Every edge-cycle length divides $L$. If $F(d)$ counts the edges fixed by $g^d$, then $F(d)=\sum_{\ell\mid d}\ell c_\ell(g)$ for $d\mid L$. In increasing divisor order, recover

```math
 c_d(g)=\frac{F(d)-\sum_{\ell\mid d,\,\ell\lt d}\ell c_\ell(g)}{d}.
```

Averaging the resulting polynomials with weights $w$ gives the formula implemented in count.py. The signed-type and fixed-power method is established in Chen's work. [Chen (1993)](https://doi.org/10.1137/0406028)

## Two red edges

For $n\ge2$, $T(n,2)=2(n-1)$. For two parallel edges, their off-direction bit strings have Hamming distance $1,\ldots,n-1$. This distance is invariant, and flips and coordinate permutations put any pair with a prescribed distance into the same orbit. For perpendicular edges, their bit strings restricted to the $n-2$ unused directions have distance $0,\ldots,n-2$. Independent coordinate flips in the two edge directions normalize the fixed bit of each edge in the other's direction. Flips and permutations on the unused coordinates then give one orbit for each distance. The two direction cases are invariant and exhaust all pairs. In particular, the increase from $k=1$ to $k=2$ is strict for $n\ge2$.
