"""The PySR search on the training galaxies. Usage: python3 pysr_search.py SEED INPUTS MINUTES MAXSIZE [shuffle]

INPUTS, comma separated: c (imaging colour), x ([N II] width / 10 A), h (Halpha width / 100 A), s ([S II]/Halpha),
q (axis ratio), m (stellar mass / 1e10). The original seven-input run also had the galaxy radius r, which is not in the tables.
Prints and saves accuracy against complexity; pysr_front.csv joins the runs."""

import os
import sys

os.environ.setdefault("JULIA_NUM_THREADS", "1")
import numpy as np
import pandas as pd
from pysr import PySRRegressor

seed, names, minutes, maxsize = int(sys.argv[1]), sys.argv[2].split(","), float(sys.argv[3]), int(sys.argv[4])
shuffle = len(sys.argv) > 5
t = pd.concat([pd.read_csv(f"{os.path.dirname(os.path.abspath(__file__))}/train_{i}.csv") for i in (1, 2, 3, 4)])
v = pd.DataFrame({"c": t.c, "x": t.w_n2 / 10, "h": t.w_ha / 100, "s": 10**t.s2ha, "q": t.ba, "m": 10 ** (t.mass - 10)})
s = np.hypot(t.e, 0.03).to_numpy()
rng = np.random.default_rng(seed)
i = rng.choice(len(t), 6000, replace=False)
x, y = v[names].to_numpy()[i], t.d.to_numpy()[i]
if shuffle:
    x = x[rng.permutation(len(x))]
inner = {k: {"sqrt": 0, "log": 0, "exp": 0, "square": 1} for k in ("sqrt", "log", "exp")}
inner["sqrt"]["log"] = 1
inner["square"] = {"square": 0, "exp": 0, "sqrt": 0, "log": 1}
model = PySRRegressor(
    niterations=10**6,
    timeout_in_seconds=60 * minutes,
    populations=12,
    population_size=40,
    ncycles_per_iteration=300,
    binary_operators=["+", "-", "*", "/"],
    unary_operators=["sqrt", "log", "exp", "square"],
    nested_constraints=inner,
    maxsize=maxsize,
    parsimony=1e-4,
    elementwise_loss="l(p,t,w)=(z=(p-t)*sqrt(w); 2*(sqrt(1+z^2)-1))",
    parallelism="serial",
    deterministic=True,
    random_state=seed,
    progress=False,
    verbosity=0,
    temp_equation_file=True,
)
model.fit(x.astype(np.float32), y.astype(np.float32), weights=(1 / s[i] ** 2).astype(np.float32), variable_names=names)
e = model.equations_[["complexity", "loss", "equation"]].copy()
e["loss"] *= np.sum(1 / s[i] ** 2) / len(i)  # mean robust loss per galaxy
allx = v[names].to_numpy()
if shuffle:
    allx = allx[rng.permutation(len(allx))]
e["rms"] = [np.sqrt(np.average((t.d - model.predict(allx, index=k)) ** 2, weights=1 / s**2)) for k in range(len(e))]
e.insert(0, "run", f"{'shuffled ' if shuffle else ''}{'+'.join(names)}, seed {seed}")
e.to_csv(f"front_{'-'.join(names)}_{seed}{'_shuffled' if shuffle else ''}.csv", index=False)
print(e.round(5).to_string(index=False))
