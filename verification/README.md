# Reproduce the finite checks

From the project root, with Python 3.10 or newer using only the standard library, run

```sh
python3 verify.py
```

The checks differentiate exact binomial probabilities and enumerate 512 flat strings on a three-by-three torus. They test odd patch sizes through 15 at three detector contrasts with rational arithmetic. Both horizontal signs and all vertex potentials modulo a global flip are included. They check the boundary and holonomy constraints.

The last line begins with `PASS`. Run without the Python optimization flag so assertions remain active. The [analytic proof](../science/result.md) supplies the general claim.

[Source](../verify.py) · [Overview](../README.md)
