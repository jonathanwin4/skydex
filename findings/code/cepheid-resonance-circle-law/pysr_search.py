"""PySR search on complex numbers: z2 = R21 exp(i phi21) as a function of x = log10 P and the first amplitude A.

usage: python pysr_search.py velocity|light SEED MINUTES [shuffle]
"shuffle" detaches the periods from the curve shapes. Prints the accuracy-complexity front (pysr_front.csv holds ours).
The search is multithreaded, so a rerun gives the same formulas but not the same digits.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from pysr import PySRRegressor

here = Path(__file__).resolve().parent
kind, seed, minutes = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
if kind == "velocity":
    d = pd.read_csv(here / "velocity_z2.csv")
    d, floor, size = d[d.set == "hocde24"], 4, 17
else:
    d = pd.read_csv(here / "light_z2.csv")
    d, floor, size = d[d.set == "lmc_odd"], 8, 21
x, A, z = np.log10(d.P.values), d.A1.values, (d.re + 1j * d.im).values
b = np.clip(np.floor(x / 0.1).astype(int), 1, 13)
w = 1 / np.maximum(np.bincount(b, minlength=14)[b], floor)      # equal weight per 0.1-dex period bin
if "shuffle" in sys.argv:
    p = np.random.default_rng(1000 + seed).permutation(len(x))
    z, A = z[p], A[p]
m = PySRRegressor(niterations=1_000_000, timeout_in_seconds=60 * minutes, populations=12, population_size=40,
                  ncycles_per_iteration=300, binary_operators=["+", "-", "*", "/"], unary_operators=[], maxsize=size,
                  elementwise_loss="loss(p, t, w) = w * abs(p - t)", complexity_of_constants=1, parsimony=1e-4,
                  random_state=seed, progress=False, verbosity=0, temp_equation_file=True)
m.fit(np.stack([x, A], 1).astype(np.complex64), z.astype(np.complex64), weights=(w / w.mean()).astype(np.float32),
      variable_names=["x", "A"])
print(m.equations_[["complexity", "loss", "equation"]].to_string(index=False))
