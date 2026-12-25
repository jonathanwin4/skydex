"""Fits every formula to the training galaxies, scores them on the unseen galaxies and runs the controls.

Usage: python3 reproduce.py             the attached tables: all training galaxies, samples of the two test sets (under a minute)
       python3 reproduce.py FOLDER      the full tables made by select_galaxies.py; this wrote results.json
Scores use the frozen constants (frozen_constants.json), which the first step refits and compares."""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor

from dustlaw import FLOOR, FROZEN, MODELS, PUBLISHED, err, fit, law, lsig, rms

HERE = Path(__file__).resolve().parent
FULL = Path(sys.argv[1]) if len(sys.argv) > 1 else None
rng = np.random.default_rng(1)
LAW, UV = "This law", "Koyama"
out = {"constants": {}, "scores": {}, "bins": [], "controls": {}}


def load(name):
    if FULL:
        return pd.read_csv(FULL / f"{name}.csv")
    return pd.concat([pd.read_csv(f) for f in sorted(HERE.glob(f"{name}*.csv"))], ignore_index=True)


train = load("train")
frozen = json.loads((HERE / "frozen_constants.json").read_text())
for name, (f, p0) in MODELS.items():
    t = train[train.hu.notna()] if UV in name else train
    p = fit(f, p0, t)
    out["constants"][name] = {"frozen": frozen[name], "refitted": p.round(4).tolist(), "rms on training": round(rms(t.d - f(p, t), err(t)), 4)}
plates = [g for _, g in train.groupby("plate")]
boot = [fit(law, FROZEN, pd.concat([plates[i] for i in rng.integers(0, len(plates), len(plates))])) for _ in range(60)]
out["constants"][LAW]["error"] = np.std(boot, axis=0).round(4).tolist()
print(json.dumps(out["constants"][LAW]))


def inputs(t, n):
    x = np.column_stack([t.c, t.w_n2, t.n2ha, t.s2ha, t.w_ha, t.mass, lsig(t), t.z])
    return x[:, :n]


trees = {}
for n, name in ((2, "No formula: trees with the same two inputs"), (8, "No formula: trees with eight inputs")):
    trees[name] = HistGradientBoostingRegressor(max_iter=200, learning_rate=0.07, min_samples_leaf=80, random_state=0)
    trees[name].fit(inputs(train, n), train.d, sample_weight=1 / err(train) ** 2)


def predictions(t, uv=False):
    sdss = "lha" in t
    q = {n: np.asarray(f(frozen[n], t)) for n, (f, _) in MODELS.items() if (UV not in n or uv) and ("Xiao" not in n or sdss)}
    q |= {n: np.asarray(f(t)) for n, f in PUBLISHED.items() if UV not in n or uv}
    q |= {n: m.predict(inputs(t, 2 if "two" in n else 8)) for n, m in trees.items()}
    return q


def table(t, q, block, offset=False, draws=400):
    """rms of every formula, and how often resampled plates or sky cells would favour the law."""
    r = {n: np.asarray(t.d) - p for n, p in q.items()}
    median = {n: float(np.median(v)) for n, v in r.items()}
    if offset:  # one free constant per formula
        r = {n: v - median[n] for n, v in r.items()}
    w = 1 / np.asarray(err(t)) ** 2
    _, g = np.unique(block, return_inverse=True)
    k = g.max() + 1
    pick = rng.multinomial(k, np.full(k, 1 / k), draws)
    norm = pick @ np.bincount(g, w)
    b = {n: np.sqrt(pick @ np.bincount(g, w * v**2) / norm) for n, v in r.items()}
    rows = {}
    for n, v in r.items():
        gain = b[n] - b[LAW]
        rows[n] = {"rms": rms(v, err(t)), "median": median[n], "minus law": rms(v, err(t)) - rms(r[LAW], err(t))}
        rows[n]["sigma"] = gain.mean() / gain.std() if n != LAW else 0.0
    return pd.DataFrame(rows).T.sort_values("rms")


def show(label, t, *a, **k):
    s = table(t, *a, **k)
    out["scores"][label] = {"galaxies": len(t), "table": s.round(5).T.to_dict()}
    print(f"\n{label}: {len(t)} galaxies\n{s.round(4).to_string()}")


def subset(q, k):
    return {n: v[k] for n, v in q.items()}


sdss, desi, first = load("sdss_test"), load("desi_test"), load("desi_first") if FULL else None
q = predictions(sdss)
show("SDSS", sdss, q, sdss.plate)
t = sdss[sdss.hu.notna()]
show("SDSS with GALEX ultraviolet", t, predictions(t, uv=True), t.plate)
q = predictions(desi)
show("DESI", desi, q, desi.cell)
show("DESI, one offset per formula", desi, q, desi.cell, offset=True)
for side, name in (("N", "north"), ("S", "south")):
    k = (desi.phs == side).to_numpy()
    show(f"DESI {name}, one offset per formula", desi[k], subset(q, k), desi.cell[k], offset=True)
if FULL:
    q = predictions(first)
    show("DESI, first set to z = 0.3", first, q, first.cell)
    show("DESI, first set to z = 0.3, one offset per formula", first, q, first.cell, offset=True)
    k = (first.z < 0.2).to_numpy()
    show("DESI, first set, z < 0.2, one offset per formula", first[k], subset(q, k), first.cell[k], offset=True)

EDGES = {
    "c": [-0.45, -0.2, -0.12, -0.04, 0.04, 0.1, 0.35],
    "w_n2": [0, 4, 8, 12, 16, 24, 200],
    "z": [0.02, 0.05, 0.08, 0.11, 0.15, 0.2, 0.25, 0.3],
    "mass": [7, 8.5, 9, 9.5, 10, 10.5, 11, 12.5],
    "ba": [0.05, 0.3, 0.45, 0.6, 0.75, 0.9, 1.01],
    "sigma": [0, 60, 80, 100, 130, 200, 1000],
}
for label, t in (("SDSS", sdss), ("DESI", desi), ("DESI first", first)):
    if t is None:
        continue
    r = t.d - law(FROZEN, t)
    for col, edges in EDGES.items():
        if col in t:
            for lo, hi in zip(edges[:-1], edges[1:]):
                k = (t[col] >= lo) & (t[col] < hi)
                if k.sum() > 20 and not (label == "DESI" and col == "z" and lo >= 0.2):
                    v = r[k]
                    e = 1.2533 * v.std() / np.sqrt(len(v))
                    row = {"set": label, "column": col, "from": lo, "to": hi, "n": len(v), "x": round(float(t[col][k].median()), 4)}
                    out["bins"].append(row | {"median": round(float(v.median()), 4), "error": round(float(e), 4)})

# ---------------------------------------------------------------- controls, on unseen SDSS galaxies below z = 0.2
t = sdss[sdss.z < 0.2].reset_index(drop=True)
C = out["controls"]


def refit(t):
    return round(rms(t.d - law(fit(law, FROZEN, t), t), err(t)), 4)


def mixed(t, cols, by=None):
    """Swap the columns between galaxies, everywhere or only among 1/40 of the sample with similar values of `by`."""
    t, s = t.copy(), t
    group = np.zeros(len(t), int) if by is None else pd.qcut(t[by], 40, labels=False).to_numpy()
    a, b = np.lexsort((rng.random(len(t)), group)), np.lexsort((rng.random(len(t)), group))
    for c in cols:
        v = t[c].to_numpy().copy()
        v[a] = s[c].to_numpy()[b]
        t[c] = v
    return t


C["real data, law refitted"] = refit(t)
C["no formula at all (constant)"] = round(rms(t.d - np.average(t.d, weights=1 / err(t) ** 2), err(t)), 4)
C["mass relation (Garn & Best form)"] = round(rms(t.d - MODELS["Garn & Best 2010 (mass)"][0](frozen["Garn & Best 2010 (mass)"], t), err(t)), 4)
C["colour and nitrogen shuffled together"] = refit(mixed(t, ["c", "w_n2"]))
C["shuffled only among galaxies of equal mass"] = refit(mixed(t, ["c", "w_n2"], "mass"))
C["colour shuffled"] = refit(mixed(t, ["c"]))
C["nitrogen shuffled"] = refit(mixed(t, ["w_n2"]))
C["nitrogen shuffled among galaxies of equal colour"] = refit(mixed(t, ["w_n2"], "c"))
mock = t.assign(d=law(FROZEN, t) + rng.normal(0, 1, len(t)) * np.hypot(t.e, 0.028))
C["mock with the law true: constants returned"] = fit(law, FROZEN, mock).round(4).tolist()
p = fit(lambda p, t: law(p, t) + p[4], FROZEN + [0.0], train)
C["zero-dust ratio left free: Halpha/Hbeta"] = round(float(10 ** (FLOOR + p[4])), 3)
p = fit(lambda p, t: law(p[:4], t.assign(w_n2=t.w_n2 * 10 / p[4])), FROZEN + [10.0], train)
C["nitrogen scale left free (10 in the law), Angstrom"] = round(float(p[4]), 2)
p = fit(lambda p, t: law(p[:4], t) + p[4], FROZEN + [0.0], desi)
C["law with an offset refitted on DESI"] = p.round(4).tolist()
C["law refitted on unseen SDSS"] = fit(law, FROZEN, sdss).round(4).tolist()
print("\n", json.dumps(C, indent=1))

# ---------------------------------------------------------------- JWST, exploratory: Hbeta/Halpha so that faint Hbeta is kept
j = pd.read_csv(HERE / "jwst.csv")
pred = {LAW: 10 ** -law(FROZEN, j)}
pred["Garn & Best 2010 (mass)"] = 10 ** -MODELS["Garn & Best 2010 (mass)"][0](frozen["Garn & Best 2010 (mass)"], j.assign(mass=j.mass.clip(7.5, 11.5)))
out["JWST"] = {}
for label, k in {
    "all": j.z > 0,
    **{f"z {a}-{b}": (j.z >= a) & (j.z < b) for a, b in ((0.7, 1.5), (1.5, 2.5), (2.5, 3.5), (3.5, 5), (5, 7.5))},
    **{f"log mass {a}-{b}": (j.mass >= a) & (j.mass < b) for a, b in ((6, 9), (9, 9.5), (9.5, 10), (10, 10.5), (10.5, 12))},
}.items():
    row = {"galaxies": int(k.sum())}
    for n, m in pred.items():
        w = m[k] ** 2 / (j.e_hb_ha[k] ** 2 + (0.15 * m[k]) ** 2)
        row[f"measured minus predicted, dex: {n}"] = round(float(-np.log10(np.average(j.hb_ha[k] / m[k], weights=w))), 3)
    out["JWST"][label] = row
print(pd.DataFrame(out["JWST"]).T.to_string())
if FULL:
    (HERE / "results.json").write_text(json.dumps(out, indent=1))
