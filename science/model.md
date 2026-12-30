# One destructive measurement of a logical loop

Consider the square toric code with two edge qubits per cell on an L by L torus. A ground state has every star product of X and every plaquette product of Z equal to +1. Fix the vertical logical Z sign to +1. The horizontal logical Z sign is a fair hidden bit S. For either choice these conditions specify a unique ground state.

A receiver applies at most d layers of ideal disjoint nearest-neighbor gates on the edge qubits. Edges meeting at a vertex count as neighbors. It measures all qubits once in the computational basis and gets each answer independently flipped with probability $(1-\eta)/2$. The contrast $\eta$ lies in $(0,1/2]$. Global classical processing of the final string is free. Intermediate measurements and auxiliary qubits are excluded.

Write $P_e$ for the minimum average error and $V=1-2P_e$ for the optimal bias. Put $r=d+1$. For $1\le r\le L$ and sufficiently large L, there are absolute constants $c,C$ such that

```math
 \begin{array}{ll}
 \eta r\le c:
 &-\ln V=\Theta\!\left(\dfrac Lr\ln\dfrac1{\eta r}\right),\\[4pt]
 \eta r\ge C:
 &-\ln P_e=\Theta(\eta^2 Lr).
 \end{array}
```

The orders hold uniformly in the specified regimes. No exact transition constant in the intervening band is claimed. In particular when $\eta\to0$ and $L\eta\to\infty$, depth of order $1/\eta$ is necessary and sufficient for reliable readout. The constants matter at this scale.

For example, take $\eta=L^{-1/3}$. At depth $L^{1/4}$ the usable bias is exponentially small in $L^{3/4}\ln L$. At depth $L^{1/2}$ the error is exponentially small in $L^{5/6}$. The geometry of an extended logical degree of freedom makes these two exponents different.

[Bounds and local circuit](result.md) · [Related models](../references/README.md)
