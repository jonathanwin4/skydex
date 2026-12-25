"""Refits the law and all rivals on the training galaxies, scores them on the three test sets and runs the controls.
Writes results.json. Takes about a minute."""

import json
import warnings

import numpy as np
import pandas as pd
from scipy.optimize import least_squares

from lines import HERE, loss, ratios, read, sigma
from models import LAW, MODELS, PUBLISHED, SQRT, GaussianProcess, fit, temperature

warnings.filterwarnings("ignore")
rng = np.random.default_rng(1)
out = {}

sdss = read("sdss")
raw = {"train": sdss[sdss.set == "train"], "SDSS": sdss[sdss.set == "H1"], "DESI": read("desi"), "JWST": read("jwst")}
raw = {k: v.reset_index(drop=True) for k, v in raw.items()}
data = {k: ratios(v) for k, v in raw.items()}
tr = data["train"]
s = sigma(tr)
const = {}
out["constants"] = {}
for name, (f, p0) in MODELS.items():
    p, e = fit(name, tr, tr.Y, s, starts=1 if len(p0) < 4 else 12)
    const[name] = p
    out["constants"][name] = {"value": p.round(4).tolist(), "error": e.round(4).tolist()}
gp = GaussianProcess(tr, tr.Y, s)
predict = {n: (lambda d, n=n: MODELS[n][0](const[n], d)) for n in MODELS}
predict |= {n: (lambda d, f=f, p=p: f(p, d)) for n, (f, p) in PUBLISHED.items()}
predict["Gaussian process"] = gp
print("law constant a = %.4f +- %.4f" % (const[LAW][0], out["constants"][LAW]["error"][0]))


def amplitude(y, m, s):
    """One free factor: observed = A x predicted."""
    a = least_squares(lambda q: (q[0] * m - y) / s, [1.0], loss="soft_l1").x[0]
    return a, 1 / np.sqrt((m**2 / s**2).sum())


def table(d, scale=1.4, draws=4000):
    s = sigma(d, scale)
    c = {n: loss(d.Y, f(d), s) for n, f in predict.items()}
    u, g = np.unique(d.group, return_inverse=True)
    w = rng.multinomial(len(u), np.full(len(u), 1 / len(u)), draws)
    rows = {}
    for n, f in predict.items():
        gain = w @ np.bincount(g, c[n] - c[LAW], len(u))
        a, ea = amplitude(d.Y, f(d), s)
        q = np.log10(d.Y / f(d))[d.Y > 8 * 1.4 * d.eY]
        rows[n] = {
            "loss": c[n].sum(),
            "minus_law": (c[n] - c[LAW]).sum(),
            "low95": np.percentile(gain, 2.5),
            "high95": np.percentile(gain, 97.5),
            "share_law_wins": (gain > 0).mean(),
            "amplitude": a,
            "amplitude_error": ea,
            "scatter_dex": 1.4826 * np.median(abs(q - q.median())),
        }
    return pd.DataFrame(rows).T


for k in ("train", "SDSS", "DESI", "JWST"):
    t = table(data[k])
    out[k] = {"galaxies": len(data[k]), "with 4363 above 5 sigma": int((data[k].Y > 5 * 1.4 * data[k].eY).sum()), "scores": t.round(4).T.to_dict()}
    print(f"\n{k}: {len(data[k])} galaxies\n", t.round(3).to_string())

out["law against Perez-Diaz+26 below 13,500 K"] = {}
for k in ("SDSS", "DESI", "JWST"):  # the range the paper recommends; temperature as given by the paper's own formula
    d = data[k]
    c = loss(d.Y, predict[LAW](d), sigma(d))
    for n in ("Perez-Diaz+26, published", "Perez-Diaz+26, published, density rule"):
        m = predict[n](d)
        i = temperature((m * d.Ne / d.R3 / 10).to_numpy()) < 1.35
        gain = 1 - c[i].sum() / loss(d.Y, m, sigma(d))[i].sum()
        out["law against Perez-Diaz+26 below 13,500 K"][f"{k}: {n}"] = {"galaxies": int(i.sum()), "law lower by": round(gain, 3)}
print("\nbelow 13,500 K:", json.dumps(out["law against Perez-Diaz+26 below 13,500 K"], indent=1))


def refit(R2, R3, y, s):
    grid = np.r_[0:0.3:0.05, 0.3:1.2:0.02, 1.2:6:0.3]
    c = [loss(y, np.log(R3 * (a + R2**-2.0)), s).sum() for a in grid]
    return min(c), grid[int(np.argmin(c))]


def shuffle_within(by, x, size=30):
    x = x.copy()
    for q in np.array_split(np.argsort(by), max(1, len(by) // size)):
        x[q] = x[rng.permutation(q)]
    return x


out["controls"] = {}
for k, n in (("SDSS", 500), ("DESI", 100), ("JWST", 500)):
    d, r = data[k], raw[k]
    s, y = sigma(d).values, d.Y.values
    R2, R3, m = d.R2.values, d.R3.values, len(d)
    real = refit(R2, R3, y, s)[0]
    res = {"loss of the law, a refitted": real, "loss of a constant": min(loss(y, q, s).sum() for q in np.arange(0.4, 4, 0.02))}
    p = [rng.permutation(m) for _ in range(n)]
    res["shuffled R2 and R3, best"] = min(refit(R2[i], R3[i], y, s)[0] for i in p)
    q = np.array([refit(shuffle_within(R3, R2), R3, y, s)[0] for _ in range(n)])
    res["R2 shuffled at fixed R3, best"], res["share as good as real (R2)"] = q.min(), (q <= real).mean()
    q = np.array([refit(R2, shuffle_within(R2, R3), y, s)[0] for _ in range(n)])
    res["R3 shuffled at fixed R2, best"], res["share as good as real (R3)"] = q.min(), (q <= real).mean()
    wins, back = [], []
    e = {c: 1.4 * (r["e" + c] / r[c]).values for c in ("o2", "o50", "ne3")}
    ehb, e43 = 1.4 * r.ehb.values / 100, 1.4 * (d.eY.pow(2) - (d.Y.clip(lower=0.5) * r.ene3 / r.ne3) ** 2).pow(0.5).values
    a = const[LAW][0]
    for _ in range(100):
        z = rng.normal(size=(5, m))
        h, g = 1 + ehb * z[0], np.clip(1 + e["ne3"] * z[1], 0.2, None)
        r2, r3 = np.clip(R2 * (1 + e["o2"] * z[2]) / h, 0.05, None), np.clip(R3 * (1 + e["o50"] * z[3]) / h, 0.3, None)
        flat = (1.2 + e43 * z[4]) / g
        wins.append(min(loss(flat, q, s).sum() for q in np.arange(0.8, 1.6, 0.05)) - refit(r2, r3, flat, s)[0])
        true = (np.log(R3 * (a + R2**-2.0)) * (1 + 0.1 * rng.normal(size=m)) + e43 * z[4]) / g
        back.append(refit(r2, r3, true, s)[1])
    res["mock without a relation: largest gain of the law"] = max(wins)
    res["mock with the law: a recovered"] = [np.mean(back), np.std(back)]
    t = table(ratios(r, dust=False), draws=200)
    res["no dust correction: amplitude, loss, constant"] = [t.amplitude[LAW], t.loss[LAW], t.loss["constant"]]
    out["controls"][k] = {i: np.round(j, 3).tolist() for i, j in res.items()}
print("\n", json.dumps(out["controls"], indent=1))

out["bins"] = []
for k, d in data.items():
    s, f = sigma(d), predict[LAW](d)
    for col, edges in (
        ("R2", [0, 0.4, 0.6, 0.9, 1.3, 1.8, 2.4, 3, 8]),
        ("R3", [3, 3.5, 4, 5, 6, 7, 12]),
        ("z", [0, 0.05, 0.1, 0.2, 0.5, 1.5, 2.5, 3.5, 5, 7, 10]),
        ("N2", [-1, 0.02, 0.04, 0.07, 0.1, 0.15, 0.6]),
        ("O32", [0, 2, 4, 8, 16, 1000]),
        ("model", [0, 0.8, 1, 1.25, 1.5, 1.8, 2.2, 2.8, 3.6, 5, 9]),
    ):
        x = f if col == "model" else d.R3 / d.R2 if col == "O32" else d[col]
        for lo, hi in zip(edges[:-1], edges[1:]):
            i = (x >= lo) & (x < hi)
            if i.sum() >= 8:
                a, ea = amplitude(d.Y[i], f[i], s[i])
                w = f[i] / s[i] ** 2
                out["bins"].append(
                    {
                        "set": k,
                        "column": col,
                        "from": lo,
                        "to": hi,
                        "n": int(i.sum()),
                        "A": round(a, 4),
                        "error": round(ea, 4),
                        "x": round(float(np.average(x[i], weights=w)), 4),
                        "model": round(float(np.average(f[i], weights=w * f[i])), 4),
                    }
                )

pairs = pd.read_csv(HERE / "pairs_sdss_desi.csv")
a = {}
for i in ("sdss", "desi"):
    q = pd.DataFrame({c: pairs[f"{c}_{i}"] for c in ("R2", "R3", "Y", "eY")})
    a[i] = amplitude(q.Y, predict[LAW](q), sigma(q))
out["same galaxies in both surveys"] = {
    "galaxies": len(pairs),
    "amplitude SDSS": np.round(a["sdss"], 3).tolist(),
    "amplitude DESI": np.round(a["desi"], 3).tolist(),
}
print("\nsame galaxies in both surveys", out["same galaxies in both surveys"])

out["detection cut"] = {}
for k in ("SDSS", "DESI", "JWST"):
    d = data[k]
    out["detection cut"][k] = {
        f"4363 above {c} sigma": np.round(amplitude(d.Y[i], predict[LAW](d)[i], sigma(d)[i]), 3).tolist()
        for c in (0, 3, 5)
        for i in [(d.Y > c * d.eY) | (c == 0)]
    }
print("requiring 4363 to be detected changes A to", out["detection cut"])

out["temperature"] = {}
for k in ("SDSS", "DESI"):
    d = data[k][data[k].Y > 8 * 1.4 * data[k].eY]
    t = temperature(d.Y * d.Ne / d.R3 / 10)
    u = temperature(predict[LAW](d) * d.Ne / d.R3 / 10) / t
    out["temperature"][k] = {
        "galaxies": len(d),
        "median ratio": round(float(np.median(u)), 3),
        "scatter": round(float(1.4826 * np.median(abs(u - np.median(u)))), 3),
    }
print("temperature from the law / temperature from 4363:", out["temperature"])
(HERE / "results.json").write_text(json.dumps(out, indent=1))
