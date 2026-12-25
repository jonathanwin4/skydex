"""PySR search on the 632 training galaxies: Y = 10 x F(4363)/F(3869) against R2 = 3727/Hb and R3 = 5007/Hb.
Usage: python3 pysr_search.py SEED [shuffle]. One minute on one core. pysr_front.csv holds the runs used to pick the law
(same settings; they also contained two galaxies with impossible line ratios that a later cut removed)."""

import sys

import numpy as np
from pysr import PySRRegressor

from lines import ratios, read, sigma

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
d = read("sdss")
d = ratios(d[d.set == "train"].reset_index(drop=True))
x = d[["R2", "R3"]].values
if "shuffle" in sys.argv:
    x = x[np.random.default_rng(seed).permutation(len(x))]
weight = 1 / sigma(d).values ** 2
one = {"sqrt": 0, "log": 0, "exp": 0}
model = PySRRegressor(
    niterations=10**6,
    timeout_in_seconds=60,
    populations=12,
    population_size=40,
    ncycles_per_iteration=300,
    maxsize=18,
    binary_operators=["+", "-", "*", "/"],
    unary_operators=["sqrt", "log", "exp"],
    nested_constraints={k: one for k in one},
    elementwise_loss="l(p,t,w)=(z=(p-t)*sqrt(w); 2*(sqrt(1+z^2)-1))",
    parsimony=1e-4,
    parallelism="serial",
    deterministic=True,
    random_state=seed,
    progress=False,
    verbosity=0,
    temp_equation_file=True,
)
model.fit(x.astype(np.float32), d.Y.values.astype(np.float32), weights=weight.astype(np.float32), variable_names=["R2", "R3"])
front = model.equations_[["complexity", "loss", "equation"]].copy()
front["loss"] *= weight.sum()
print(front.round(1).to_string(index=False))
