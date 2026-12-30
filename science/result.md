# Random detector samples and coarse loops

We prove the [two regimes](model.md). All logarithms are natural. Constants absorb the choice of nearest-neighbor gate convention.

## What a weak detector reveals

A binary symmetric detector of contrast $\eta$ carries at most as much mutual information about any hidden variable as an erasure detector that reveals its input with probability $\eta^2$. This is the less-noisy comparison. To check it for one bit set $a=(1-\eta)/2$. The function $h(a+\eta x)-\eta^2 h(x)$ is convex on $[0,1]$, since $(a+\eta x)(1-a-\eta x)\ge x(1-x)$ and $h''(x)=-1/[x(1-x)]$. Jensen gives the desired inequality. Replace the detectors one at a time, conditioning on all other outputs. Their conditional input distribution can be arbitrary because the readout flips are independent.

Let R be the random retained set. The mutual information between the actual noisy readout and S is thus bounded by the mean information in the ideal bits of R. Their joint measurement depends only on the union of their radius-d backward neighborhoods.

A set supporting no noncontractible direct or dual cycle has the same reduced state for the two input signs. Expand any local observable in Paulis. An anticommuting stabilizer forces its expectation to vanish. Otherwise the Z and X supports are respectively closed direct and dual chains. With only contractible cycles each is a product of stabilizers. This argument applies to unions with several components and to arbitrary coherent preprocessing.

## Subcritical sampling

Tile the torus by nearly square cells of side between r and 2r in lattice units, using $\lfloor L/r\rfloor$ intervals per direction. Mark a tile if R contains any of its assigned edges. Tile events are independent and have probability at most $C_0\eta^2r^2$. The backwards region is contained in a constant-thickness enlargement in tile units. A winding cycle in it requires a chain of at least $c_0 L/r$ distinct marked tiles in a graph of bounded degree that joins tiles a bounded number of steps apart. Indeed, follow the cycle to displacement at least $L/3$ in a winding coordinate, assign each visited edge a covering marked tile and erase loops in that walk. With few tiles, at least one must be marked.

Writing $M=L/r$, a union bound over starting tiles and simple paths bounds the winding probability by $C_1 M^2 (C_2\eta^2 r^2)^{\max(1,\lceil c_0 M\rceil)}$. Each revealing set contributes at most $\ln2$ information. Pinsker's inequality gives $V^2\le2 I(S;\mathrm{readout})$. With sufficiently small $\eta r$ the polynomial factor is absorbed into the exponential, proving the upper bound on bias.

## A strip that cannot be bypassed

The two states are related by a vertical dual X loop. After depth d their distinguishing unitary is supported on a strip of at most $C Lr$ output edges. The ideal outcomes outside have a common distribution. Give these outcomes to the receiver without noise. Conditional on them the remaining noisy strings are mixtures of binary symmetric outputs on m strip bits with $m\le C Lr$. Total variation between two mixtures is at most the largest distance between two deterministic input laws after noise.

For any two input strings their output affinity is at least $(1-\eta^2)^{m/2}$. Total variation is at most the square root of one minus squared affinity. Hence

```math
 P_e\ge \tfrac14(1-\eta^2)^m .
```

For $\eta\le1/2$ this proves the desired lower bound on failure in the large-contrast regime. It also explains why the area of the entire torus is too generous a count of useful detectors when d is small.

## Building a coarse reader on the data qubits

Choose a block side s proportional to r with a sufficiently small proportionality constant, using nearly equal intervals of lengths between s and 2s. Assume s exceeds an absolute constant for now. Along each coarse edge compute its Z parity at one end by a nearest-neighbor CNOT sweep. These straight paths use disjoint edge bits. A CNOT acts by addition modulo two on computational strings. All the operations through this construction are reversible permutations in that basis.

Each block needs space for many copies of its bottom and left edge parities. A zero-plaquette-sum condition supplies that space **inside** the block. Pick disjoint elementary plaquettes strictly in its interior on a spacing-three grid. On each, carry out a constant-length CNOT sweep around three successive edges and into the fourth. That last edge is now zero on every string in the support. This holds coherently and produces at least $c_3 s^2$ clean positions without changing the coarse edge bits.

Route the two parity bits and equal-sized disjoint sets of zeros to two rectangular patches in the block. A square mesh permutation takes linear depth in s. For completeness, assign horizontal edge qubits to their left cell and vertical ones to their bottom cell, so each block has a rectangular array of two-wire sites. Adjacent site swaps of selected wires cost a constant number of edge-local swaps, scheduled by a bounded coloring. View the two wires as doubled columns. For a prescribed permutation form the bipartite multigraph of source and target rows. It is regular of degree equal to the row length. Decompose into perfect matchings by Hall's theorem and assign each matching one intermediate column. Permute within rows to those columns, then within columns to target rows, then within rows to target columns. Odd-even transposition realizes each line permutation in linear depth. Unused wires can be routed arbitrarily to complete the permutation.

Copy each parity along the first row of its patch and then simultaneously down columns. A constant fraction of $s^2$ independent terminal detector outcomes now report each coarse bit. The circuit depth is at most a fixed multiple of s. For bounded r where this construction does not fit, directly reading a horizontal loop gives bias $\eta^L$, enough for the small-contrast statement.

## Two ways to use the same circuit

Use odd patch size $m=\Theta(s^2)$ and majority decisions. For small $\eta\sqrt m$ the majority bias is at least $c_4\eta\sqrt m$. Indeed differentiating the binomial tail in the contrast gives

```math
 \frac{d V_m}{d\eta}=
 m\binom{m-1}{(m-1)/2}
 \left(\frac{1-\eta^2}{4}\right)^{(m-1)/2},
```

which stays of order $\sqrt m$ in that window. Multiplying the independent biases on a single coarse loop attains the small-contrast order. Conditional on the ideal string the reported error bits are independent, and their law is independent of that string by detector symmetry.

For large $\eta r$, each coarse error probability is at most $p_*=\exp(-c_5\eta^2r^2)$ by Hoeffding. Coarse plaquettes still have even parity because interior edges cancel. Thus the observed defects are the boundary of the error chain on the dual lattice. Choose a minimum-length chain with that boundary and flip it. A wrong holonomy implies a noncontractible simple cycle in the symmetric difference. At least half its edges must be true errors, since toggling the cycle cannot shorten the chosen correction. If H is the number of intervals per axis, a union bound for cycles of length l gives

```math
 P_e\le C_6 H^2\sum_{l\ge H} 3^l 2^l p_*^{l/2}
 \le e^{-c_7\eta^2 Lr}
```

when $\eta r$ is sufficiently large, since $H=\Theta(L/r)$. In the first inequality the factor three counts choices without immediate reversal. This proves the matching upper bound on error.

The circuit consumes the encoded state. It neither repairs a noisy ground state nor certifies that an arbitrary input lies in the code.

[Return to the readout question](../README.md)
