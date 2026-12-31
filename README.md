# Reading a toric logical bit with weak detectors

**How much local processing rescues a logical loop when the final detectors are barely better than guessing?**

On a torus of side L, the decisive scale is detector contrast η times one plus the local circuit depth d. At a sufficiently small value the best bias over guessing is exponentially small. At a sufficiently large value the best error becomes exponentially small, with exponent of order η²L(d+1).

For detector contrast L to the power −1/3, reliable readout needs and admits depth of order the cube root of L. A reversible circuit uses the plaquette constraints to produce its own clean workspace.

A ground state with a fixed second logical sign is supplied. Each output is read once with independent assignment noise. Intermediate gates are ideal and the measurement consumes the state. The order bounds leave the constant-sized crossover open.

## [Logical Y with weak detectors](science/weak-logical-y.md)

At detector bias η tending to zero with Lη diverging, the optimal depth for success 3/4 has order 1/η. Four single flips defeat the direct diagonal pattern. The [joint analysis](science/weak-logical-y.md) connects this model with [Quantum-Logical-Y-Readout](https://github.com/GoGoKo699/Quantum-Logical-Y-Readout).

## Read and check

Start with [the physical model and theorem](science/model.md) or go directly to [the proof](science/result.md). The [source comparison](references/README.md) identifies the inherited tools. For a guided route, use [the learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).

Run `python3 verify.py` from this directory. The checks differentiate exact binomial probabilities and enumerate 512 flat strings on a three-by-three torus. See [requirements and expected output](verification/README.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
