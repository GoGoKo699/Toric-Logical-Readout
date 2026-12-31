# A local terminal reader for planar logical Y

On an ideal odd $`L\times L`$ rotated surface-code patch, supply one of the two logical $`Y`$ eigenstates with equal priors. Allow ideal nearest-neighbor Clifford layers, free single-qubit Cliffords and no extra qubits. Measure every site once at the end in the computational basis. Reports flip independently with probability $`(1-\eta)/2`$. Classical decoding is free.

As $`\eta\to0`$ and $`L\eta\to\infty`$, the least two-qubit depth for success at least $`3/4`$ is **of order $`1/\eta`$**. The upper bound actually attains any fixed error target above zero with a target-dependent constant. Its two triangular regions protect different Paulis. Only a bounded number of coarse signs at their common corner need to be trusted individually.

## Geometry and the corner test

Use zero-based row and column coordinates. An interior square with upper left corner $`(r,c)`$ has an X check for even $`r+c`$, Z otherwise. Weight-two X checks start on the left at odd rows and on the right at even rows. Weight-two Z checks start on top at even columns and on the bottom at odd columns. Thus every row represents logical X and every column represents logical Z. With the convention $`Y_L=iX_L Z_L`$ we need just the product

```math
Y_{00}\prod_{j=1}^{L-1}X_{0j}\prod_{i=1}^{L-1}Z_{i0}.
```

First take the fine product measurement of X above the diagonal, Z below it and Y on it. For every odd $`L\ge5`$ the single-report flips taking one ideal logical support to the other are exactly

```math
(0,0),\quad (0,1),\quad (1,0),\quad (2,0).
```

A flip must hit the displayed product. Every other site on its arms belongs to an entirely measured X or Z check on that arm and hence cannot flip alone. Conversely, conjugating by column-zero Z changes only the corner report while interchanging logical signs. The top Z check at column zero toggles the corner and its right neighbor. Column-one Z, that top check and column-zero Z together preserve the sign and toggle only $`(1,1)`$. Combining this with row-one X interchanges the signs and toggles only $`(1,0)`$. The left X check starting there moves that flip to $`(2,0)`$. These Pauli operations give bijections of the supports.

## Why small depth loses the logical sign

A binary symmetric report of contrast $`\eta`$ is bounded in mutual information about any hidden variable by revealing its input with probability $`\eta^2`$, otherwise erasing. Indeed for binary entropy $`h`$ and $`a=(1-\eta)/2`$, the function $`h(a+\eta x)-\eta^2h(x)`$ is convex, by differentiation and $`(a+\eta x)(1-a-\eta x)\ge x(1-x)`$. Apply Jensen to the conditional input probabilities. Replace reports one at a time conditioning on all other outputs, using independence of detector noise.

At depth $`d`$ the surviving ideal reports depend only on the union of their radius-$`d`$ backward neighborhoods. If this region distinguishes the two signs it must support a Pauli representative of logical Y, by the stabilizer expansion of the two density matrices. Its X support has odd overlap with each column. In the graph of sites adjacent also along diagonals, each connected component of the X support commutes separately with all Z checks since each check has diameter one in that graph. A component odd on the first column is therefore odd on every column, as the product of two column representatives is a Z stabilizer. Some component spans the square.

Tile the lattice by intervals of lengths between $`r=d+1`$ and $`2r`$ in each direction. In the proposed low-depth regime $`r\eta\le c`$, the number $`H=\lfloor L/r\rfloor`$ per side tends to infinity. Mark tiles with at least one surviving site. Marks are independent with probability at most $`4r^2\eta^2`$. A spanning component requires a simple path of at least $`c_0H`$ marked tiles in a graph joining tiles at bounded tile distance. Indeed assign each site along a crossing to a covering marked tile, follow consecutive assignments and erase loops. A union bound gives probability at most $`C H^2(C' r^2\eta^2)^{c_0H}`$ for small enough $`c`$. This vanishes. Even granting one full bit per revealing mask, the information goes to zero, excluding success $`3/4`$ by the binary entropy bound.

## Replacing a long fold by two wedges

For the construction start afresh with a block length $`s=\lceil K/\eta\rceil`$, for a large constant $`K`$. Partition each axis identically into $`H=\lfloor L/s\rfloor`$ intervals of lengths between $`s`$ and $`2s`$. Write $`B(i)`$ for the zero-based interval index. We specify commuting signs first, then implement them without spare input qubits.

For X checks use their upper left coordinates $`(r,c)`$ including $`c=-1`$ and $`c=L-1`$ for left and right half checks. For each $`0\le r\le L-2`$, these checks tile rows $`r,r+1`$. Thus a site in row $`i`$ is incident to checks at $`r=i-1,i`$, omitting rows outside the range. Each incident check has $`c=j-1`$ or $`j`$ for a site in column $`j`$.

1. Group checks by the tile $`(A,B)=(B(r),B(\max(0,c)))`$ of their anchor. Retain as graph vertices only groups with $`B-A\ge2`$. All their sites are strictly above the diagonal. A vertex imposes the product of its X checks, of known sign $`+1`$.
2. For each physical site, list its retained incident vertices modulo two. Equal endpoints cancel. Within each physical tile combine sites having the same nonempty list into one X parity, separating top-row sites from all others. A two-vertex list gives an edge. A one-vertex list gives an edge to a fresh degree-one terminal, designated top if on the top row and free otherwise. No top-row site has two incident checks.
3. Top-row sites with empty lists, excluding the corner, give a separate parity per occupied tile. There are only boundedly many such tiles because their incident check has column block at most one. Call these the fringe. Empty lists elsewhere need no X report.

At each vertex, the product of its incident edge signs equals the vertex check product. The product of the top terminal signs and the fringe signs is exactly the X arm of the logical observable. Repeat with rows and columns exchanged for Z checks, obtaining the Z arm. After transposition the checkerboard choice reverses, but each successive pair of rows is still tiled, including its half check. All sites used for Z lie strictly below the original diagonal. Add the single corner Y. The entire list has disjoint supports.

Each tile has a bounded number of parities since incident anchors differ by at most one from its own tile indices. Vertex degree is also bounded since each vertex reaches only boundedly many tiles. Every site used lies on a first row or first column of a tile. Away from those lines the two incident checks have the same anchor tile and cancel. For the X graph the possible missing check on the bottom row is harmless, as no vertex in the last row of tiles is retained. The transposed argument handles Z.

## Realizing the signs at depth proportional to the tile side

Each tile has $`\Omega(s^2)`$ disjoint interior elementary checks avoiding all selected sites, for example on a spacing-three grid with a margin of two. Rotate these checks to Z products and use a constant number of adjacent CNOT gates on each to place their known positive parity on one qubit. Those positions are now exactly zero and factor out on the ideal code. This work is disjoint from the selected supports.

Rotate each selected sign to a Z product. Within each tile route each parity's sites to a contiguous row segment or a bounded number of rows. Indeed the total support occupies at most two tile sides. Compute each parity into one position by a CNOT sweep, joining the bounded number of partial signs by swaps and CNOTs. The computation is reversible and takes depth $`O(s)`$. Each nearby rectangular mesh permutation also takes depth $`O(s)`$. To see this, form the regular bipartite multigraph of source and destination rows with one edge per qubit. Decompose it into perfect matchings, assign a distinct intermediate column to each matching, and permute along rows, columns and rows. Odd-even transposition on each line has linear depth.

Now allocate a separate rectangular patch of $`\Omega(s^2)`$ clean positions to each sign, reducing the absolute area fraction as necessary. Route its computed bit to a corner of that patch, and copy in the Z basis across the first row and then down the columns in parallel. Complete all permutations on unused positions arbitrarily. There is only one terminal readout. This circuit realizes the joint distribution of the desired signs with many redundant reports per sign, by linearity on computational strings after the basis changes. No intermediate outcome has been used.

Take an odd number of copies per sign and use majority. Conditional on the ideal signs, these effective errors are independent, with probability at most $`p_*=\exp(-c_1\eta^2s^2)`$ by Hoeffding. Detector symmetry makes their law independent of the ideal signs.

## Why a long boundary does not cost a logarithm

For each graph correct a minimum number of edge reports to restore even parity at every retained vertex. Terminals have no constraints. An error in the corrected top parity means that the symmetric difference of the true errors and the chosen correction has odd incidence at the top terminals in total. The difference is even at every retained vertex. Decomposing it into cycles and paths therefore gives a simple top-to-free path. Toggling that path preserves feasibility, so at least half its edges must have had actual errors.

If the path has length $`h`$, its top vertex has $`A=0`$. Across an internal edge each tile index changes by at most one. A free terminal has a retained endpoint with $`B-A\le3`$, since the other incident check is in a neighboring omitted group with difference at most one. The physical bottom boundary cannot be incident to a retained vertex. Therefore the initial column index satisfies $`B\le 3+2h`$. This leaves at most $`C(h+1)`$ possible initial edges, **uniformly in the side length**. In particular short harmful paths stay near the corner. Unrelated harmless cycles may occur elsewhere.

With maximum degree bounded by $`\Delta`$, the two graphs and all separately trusted corner and fringe signs contribute error at most

```math
C_2 p_*+C_3\sum_{h\ge1}(h+1)(2\Delta\sqrt{p_*})^h .
```

The factor $`2^h p_*^{h/2}`$ bounds the chance of a majority of errors on a specified path. Choosing $`K`$ large gives the desired fixed error. The argument concerns ideal preprocessing of a supplied patch and independent terminal flips. It gives no threshold for noisy circuit gates.

## Context

The [toric detector comparison and clean workspace construction](https://github.com/GoGoKo699/Toric-Logical-Readout/blob/4babc71ed519d2941ece79a5287756ad59e0967c/science/result.md) supply the sampling and amplification principles. The [planar logical convention](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout/blob/6eef96442e80a417e9190179c7d2303d6c28d9e4/science/readout.md) identifies the corner product. The path count adapts [Dennis et al.](https://arxiv.org/abs/quant-ph/0110143) to a junction with a bounded number of short harmful paths. [Gidney](https://arxiv.org/abs/2302.07395) studies diagonal twist fusion over multiple rounds. The two wedges here use only nearest-neighbor gates and one terminal report layer.

## Reproducing the example

Run `python3 verification/check_weak_logical_y.py` from the repository root. The [check](../verification/check_weak_logical_y.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Toric-Logical-Readout/tree/4babc71ed519d2941ece79a5287756ad59e0967c/science) and the [second model](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout/tree/6eef96442e80a417e9190179c7d2303d6c28d9e4/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
