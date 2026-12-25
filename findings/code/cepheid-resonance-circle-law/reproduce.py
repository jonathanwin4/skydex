"""Circle law for the second harmonic of classical Cepheids: refit, held-out tests and controls.

  z2 = R21 exp(i phi21) = a A1 + k / (log10 P - x0)          velocities, A1 in 100 km/s, sine series
  z2 = c0 + A1 (a + b log10 P) + k / (log10 P - x0)          light, A1 in mag, cosine series

Every constant is complex. Given x0 the law is linear in the others, so only (Re x0, Im x0) is searched.
Input: velocity_z2.csv and light_z2.csv in this folder. Needs numpy, scipy, pandas. Runs in about a minute.
Writes results.json next to this file.
"""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
SCALE = 0.03      # residual size at which the loss turns from quadratic to linear
CLIP = 0.25       # residuals are clipped here in the error measure E
START_RV = ((0.95, -0.08), (1.0, -0.15), (0.9, -0.1))
START_LIGHT = ((0.93, -0.17), (1.0, -0.1))


def period_weights(x, floor):
    """Equal weight per 0.1-dex period bin, so that crowded periods do not decide the fit."""
    b = np.clip(np.floor(x / 0.1).astype(int), 1, 13)
    w = 1 / np.maximum(np.bincount(b, minlength=14)[b], floor)
    return w / w.mean()


def robust_solve(M, z, w, n=25):
    """Complex linear least squares with a pseudo-Huber loss. Returns constants and cost."""
    ww = w.copy()
    q = None
    for _ in range(n):
        s = np.sqrt(ww)[:, None]
        new = np.linalg.lstsq(M * s, z * s[:, 0], rcond=None)[0]
        done = q is not None and np.max(np.abs(new - q)) < 1e-6
        q = new
        if done:
            break
        ww = w / np.sqrt(1 + np.abs(z - M @ q) ** 2 / SCALE**2)
    r2 = np.abs(z - M @ q) ** 2 / SCALE**2
    return q, float(np.sum(w * 2 * (np.sqrt(1 + r2) - 1)))


def pole_columns(x, A, x0, kind):
    extra = [A] if kind == "rv" else [np.ones_like(x), A, A * x]
    return np.stack([1 / (x - x0)] + extra, 1).astype(complex)


def fit_pole(x, A, z, kind, starts=None):
    w = period_weights(x, 4 if kind == "rv" else 8)
    starts = starts or (START_RV if kind == "rv" else START_LIGHT)

    def cost(p):
        return 1e6 if abs(p[1]) < 0.004 else robust_solve(pole_columns(x, A, complex(*p), kind), z, w)[1]

    best = min(
        (
            minimize(cost, s, method="Nelder-Mead",
                     options=dict(xatol=1e-4, fatol=1e-3, maxiter=300,
                                  initial_simplex=[s, (s[0] + 0.05, s[1]), (s[0], s[1] * 1.3)]))
            for s in starts
        ),
        key=lambda o: o.fun,
    )
    x0 = complex(*best.x)
    return x0, robust_solve(pole_columns(x, A, x0, kind), z, w)[0], best.fun


# Published-type rivals, refitted to the same training stars with the same loss and amplitude terms.
def rival_columns(x, A, name, kind):
    n, pieces = {"one polynomial, degree 5 (Tanvir+05 form)": (5, 1),
                 "one polynomial, degree 7": (7, 1),
                 "two quadratics split at 10 d (Yoachim+09 form)": (2, 2),
                 "two cubics split at 10 d (Yoachim+09 form)": (3, 2)}[name]
    v = np.vander(x, n + 1)
    cols = [v] if pieces == 1 else [v * (x < 1)[:, None], v * (x >= 1)[:, None]]
    cols.append(np.c_[A] if kind == "rv" else np.c_[A, A * x])
    return np.concatenate(cols, 1).astype(complex)


RIVALS = ("one polynomial, degree 5 (Tanvir+05 form)", "one polynomial, degree 7",
          "two quadratics split at 10 d (Yoachim+09 form)", "two cubics split at 10 d (Yoachim+09 form)")


def balanced_error(r2, b):
    """E: root of the mean, over 0.1-dex period bins with at least 5 stars, of the mean squared residual."""
    c = np.bincount(b, minlength=16)
    s = np.bincount(b, r2, minlength=16)
    return float(np.sqrt(np.mean(s[c >= 5] / c[c >= 5])))


def compare(train, test, kind, n_boot=1000):
    """Fit law and rivals on train, score on test, with a paired bootstrap over the test stars."""
    x, A, z = train
    xt, At, zt = test
    x0, q, _ = fit_pole(x, A, z, kind)
    pred = {"law": pole_columns(xt, At, x0, kind) @ q}
    n_const = {"law": 2 + 2 * len(q)}
    w = period_weights(x, 4 if kind == "rv" else 8)
    for r in RIVALS:
        c = robust_solve(rival_columns(x, A, r, kind), z, w)[0]
        pred[r] = rival_columns(xt, At, r, kind) @ c
        n_const[r] = 2 * len(c)
    b = np.floor(xt / 0.1).astype(int)
    r2 = {k: np.minimum(np.abs(zt - p), CLIP) ** 2 for k, p in pred.items()}
    rng = np.random.default_rng(0)
    boot = {k: [] for k in r2}
    for _ in range(n_boot):
        i = rng.integers(0, len(xt), len(xt))
        for k in r2:
            boot[k].append(balanced_error(r2[k][i], b[i]))
    out = {"stars": len(xt)}
    for k in r2:
        d = np.percentile(np.array(boot["law"]) - np.array(boot[k]), [2.5, 97.5])
        out[k] = {"constants": n_const[k], "E": round(balanced_error(r2[k], b), 4),
                  "law_minus_this_95": [round(v, 4) for v in d]}
    return out


def _boot_pole(job):
    seed, x, A, z, kind, start = job
    i = np.random.default_rng(seed).integers(0, len(x), len(x))
    x0, q, _ = fit_pole(x[i], A[i], z[i], kind, (start,))
    return [x0.real, x0.imag, *np.ravel([(v.real, v.imag) for v in q])]


def pole_with_errors(data, kind, pool, n=100):
    x, A, z = data
    x0, q, _ = fit_pole(x, A, z, kind)
    B = np.array(list(pool.map(_boot_pole, [(s, x, A, z, kind, (x0.real, x0.imag)) for s in range(n)])))
    best = np.r_[x0.real, x0.imag, np.ravel([(v.real, v.imag) for v in q])]
    names = ["Re x0", "Im x0", "Re k", "Im k"] + (
        ["Re a", "Im a"] if kind == "rv" else ["Re c0", "Im c0", "Re a", "Im a", "Re b", "Im b"])
    lo, hi = np.percentile(B[:, 0], [2.5, 97.5])
    out = {"stars": len(x), "resonance_period_d": round(10**x0.real, 2), "period_95": [round(10**lo, 2), round(10**hi, 2)]}
    out.update({m: [round(float(v), 4), round(float(s), 4)] for m, v, s in zip(names, best, B.std(0))})
    k = B[:, 2] + 1j * B[:, 3]
    out["phase of k, deg"] = [round(float(np.degrees(np.angle(q[0]))), 1), round(float(np.degrees(np.angle(k / q[0])).std()), 1)]
    return out


def _control(job):
    """shuffle: periods detached from curve shapes. mock: two quadratics as truth, plus real local scatter."""
    mode, seed, x, A, z = job
    rng = np.random.default_rng(seed)
    if mode == "shuffle":
        p = rng.permutation(len(x))
        x0, q, _ = fit_pole(x, A[p], z[p], "rv")
        r = np.abs(z[p] - pole_columns(x, A[p], x0, "rv") @ q)
        return balanced_error(np.minimum(r, CLIP) ** 2, np.floor(x / 0.1).astype(int))
    w = period_weights(x, 4)
    M = rival_columns(x, A, RIVALS[2], "rv")
    truth = M @ robust_solve(M, z, w)[0]
    zz = truth.copy()
    b = np.floor(x / 0.2).astype(int)
    for t in np.unique(b):
        m = np.where(b == t)[0]
        zz[m] += (z - truth)[rng.choice(m, len(m))]
    return fit_pole(x, A, zz, "rv")[2] - robust_solve(M, zz, w)[1]


def main():
    v = pd.read_csv(HERE / "velocity_z2.csv")
    g = pd.read_csv(HERE / "light_z2.csv")
    arr = lambda d: (np.log10(d.P.values), d.A1.values, (d.re + 1j * d.im).values)
    hoc = arr(v[v.set == "hocde24"])
    new = arr(v[(v.set == "veloce") & ~v.also_in_hocde24])
    light = {s: arr(g[g.set == s]) for s in ("lmc_odd", "lmc_even", "smc", "mw")}
    R = {}
    with ProcessPoolExecutor() as pool:
        R["velocity law, Hocde+24"] = pole_with_errors(hoc, "rv", pool)
        R["velocity law, unseen VELOCE stars only"] = pole_with_errors(new, "rv", pool)
        R["velocity law, all VELOCE"] = pole_with_errors(arr(v[v.set == "veloce"]), "rv", pool)
        R["light law, LMC odd (training)"] = pole_with_errors(light["lmc_odd"], "light", pool, 24)
        for s, name in (("lmc_even", "LMC even"), ("smc", "SMC"), ("mw", "Milky Way")):
            R["light law refitted, " + name] = pole_with_errors(light[s], "light", pool, 24)
        R["held-out velocity: train Hocde+24, test unseen VELOCE"] = compare(hoc, new, "rv")
        for s, name in (("lmc_even", "LMC even"), ("smc", "SMC"), ("mw", "Milky Way")):
            R["held-out light: train LMC odd, test " + name] = compare(light["lmc_odd"], light[s], "light")
        x, A, z = hoc
        x0, q, cost = fit_pole(x, A, z, "rv")
        r = np.minimum(np.abs(z - pole_columns(x, A, x0, "rv") @ q), CLIP)
        sh = np.array(list(pool.map(_control, [("shuffle", s, x, A, z) for s in range(60)])))
        mk = np.array(list(pool.map(_control, [("mock", 5000 + s, x, A, z) for s in range(60)])))
    real = cost - robust_solve(rival_columns(x, A, RIVALS[2], "rv"), z, period_weights(x, 4))[1]
    R["control: shuffled periods"] = {"E real": round(balanced_error(r**2, np.floor(x / 0.1).astype(int)), 4),
                                      "E shuffled, mean and lowest of 60": [round(float(sh.mean()), 4), round(float(sh.min()), 4)]}
    R["control: mocks without a resonance"] = {"cost of law minus two quadratics, real data": round(real, 1),
                                               "same, 60 mocks, mean and lowest": [round(float(mk.mean()), 1), round(float(mk.min()), 1)]}
    (HERE / "results.json").write_text(json.dumps(R, indent=1))
    print(json.dumps(R, indent=1))


if __name__ == "__main__":
    main()
