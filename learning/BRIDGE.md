# From the textbook to the experiment

John Watrous, [*The Theory of Quantum Information*, 2018, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf). Section 3.1 introduces binary discrimination and trace norm. For a classical measurement record this becomes total variation, twice the optimal success probability minus one under equal prior probabilities.

## A first calculation

Three independent copies of a sign with contrast η yield majority contrast (3η − η³)/2. At contrast 0.1 this gives 0.1495. Taking the parity of three independent signs with contrast 0.1 gives contrast 0.001. A useful circuit uses redundancy before combining signs along the loop.

## What remains to be proved

An arbitrary coherent detector circuit cannot be treated as independent local votes. The converse compares the final classical noise with an erasure experiment and uses logical indistinguishability of disconnected regions. The construction puts a classical decoding problem on a coarser torus.

[Follow the 30 milestones](MILESTONES.md) · [Model](../science/model.md) · [Proof](../science/result.md)
