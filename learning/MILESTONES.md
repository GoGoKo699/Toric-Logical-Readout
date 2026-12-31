# 30 milestones

Ten preliminaries connect code geometry with classical detector information. Twenty further steps follow the two converses, construction and decoding arguments.

Within each phase, the preceding step supplies the starting point for the next question. The second phase uses the whole first phase. Each target identifies the inference to carry forward.

## Background and preliminaries

Use [Watrous, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), the [worked bridge](BRIDGE.md) and the [model](../science/model.md).

**M01 · Where do the spins live?** Draw the two labeled edges belonging to each cell on the torus.

**M02 · What is a flat string?** Relate zero plaquette parity to the support of a measured ground state.

**M03 · Which information survives flatness?** Distinguish vertex potentials from winding signs.

**M04 · What flips the target?** Show how a perpendicular dual loop changes the horizontal logical eigenvalue.

**M05 · How is success scored?** Express the best equal-prior decision by total variation.

**M06 · How noisy is one detector?** Convert the assignment error into signed contrast.

**M07 · How do independent signs combine?** Compare the power law for parity with majority amplification.

**M08 · What does a circuit layer change?** Propagate the support of a measured operator backward by one neighborhood.

**M09 · What is free at the output?** Separate global classical computation from the one counted layer of detector decisions.

**M10 · Which resources matter together?** State the inference task on the supplied codeword and identify the depth and contrast parameters.

## Mechanism and result

Follow [the proof](../science/result.md) in the order below. Use [the finite checks](../verification/README.md) to test examples and [the source comparison](../references/README.md) to place the contribution.

**M11 · How can ideal samples dominate noisy bits?** Check the entropy curvature of a binary detector.

**M12 · Why does the comparison tensorize?** Replace channels one by one conditioned on the other outputs.

**M13 · Which samples could distinguish the signs?** Expand an observable on their backward cones into Pauli operators.

**M14 · What if those supports are disconnected?** Decompose stabilizer-compatible strings into direct and dual cycles.

**M15 · How often is a tile touched?** Count retained detector positions on the scale of the circuit radius.

**M16 · Why must the marked chain be long?** Follow a winding path to macroscopic displacement and simplify its covering walk.

**M17 · How rare is this chain?** Count simple paths of marked tiles in a bounded-degree graph.

**M18 · Where does the bias exponent enter?** Relate the information of a random revealing set to decision bias.

**M19 · What survives outside one strip?** Use the conjugated logical operator to identify a common marginal.

**M20 · What if the decoder sees those outcomes perfectly?** Bound its remaining advantage by comparing deterministic inputs on the strip.

**M21 · Why is the error exponent proportional to strip area?** Estimate the product affinity and convert it into a lower bound on failure.

**M22 · How can a coarse edge be read?** Accumulate its parity along a path of neighboring CNOT gates.

**M23 · Where are the zero bits?** Convert disjoint interior plaquette checks into clean working positions.

**M24 · How can they be arranged locally?** Decompose a mesh permutation into row and column permutations.

**M25 · What fits in the depth budget?** Fill two patches from the retained signs and count every fan-out layer.

**M26 · Why does majority help at low contrast?** Differentiate the binomial tail near a fair detector.

**M27 · How is the small-bias converse matched?** Multiply the independent patch biases on one coarse loop.

**M28 · What defects appear at high contrast?** Read the plaquette violations as endpoints of a dual error chain.

**M29 · How does minimum-length decoding fail?** Find a winding cycle containing at least half actual errors and count its probability.

**M30 · Which depths are useful?** Put the two bias and error regimes together and identify the unresolved crossover constants.

[Return to the question](../README.md)

## Applying the final milestone to [logical y with weak detectors](../science/weak-logical-y.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (Cambridge, 2018) for the operational meaning of trace distance and fidelity. Identify the light cone of a short logical perturbation and distinguish detector bias from detector fidelity. Compare your calculation with the [finite check](../verification/check_weak_logical_y.py).
