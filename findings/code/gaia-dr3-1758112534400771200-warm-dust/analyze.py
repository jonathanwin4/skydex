"""Recomputes the numbers quoted for Gaia DR3 1758112534400771200. Offline, needs only NumPy.
Run from anywhere: python analyze.py"""
import csv
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
W1, W2, W3, W4 = 10.070, 10.016, 9.077, 8.483          # AllWISE
E_W4 = 0.495
ZERO = {2: 171.787, 3: 31.674, 4: 8.363}               # Jy, WISE zero points
N_SEARCH = 345929                                      # stars in the parent search
TEFF, RADIUS = 5550.0, 0.961                           # Gaia DR3, TIC v8.2


def rows(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mad(x):
    return 1.4826 * np.median(abs(x - np.median(x)))


def bb(lam, t):
    """Blackbody F_nu, arbitrary units."""
    return 1 / (lam**3 * np.expm1(14387.77 / lam / t))


# 1. WISE excess against ordinary stars of the same colour and brightness
c = np.array([[float(r[k]) for k in ("w1", "w2", "w3")] for r in rows("comparison_stars.csv")])
c12, c13 = c[:, 0] - c[:, 1], c[:, 0] - c[:, 2]
m12, m13, s12 = np.median(c12), np.median(c13), mad(c12)
print(f"comparison stars {len(c)}: W1-W2 median {m12:.3f}, scatter {s12:.3f}; "
      f"target {W1 - W2:.3f}; as red or redder {int((c12 >= W1 - W2 - 1e-9).sum())}")
phot2, phot3 = W1 - m12, W1 - m13
print(f"excess W2 {phot2 - W2:.3f} mag, W3 {phot3 - W3:.2f} mag")
flux = lambda band, m: 1e3 * ZERO[band] * 10 ** (-0.4 * m)
x2, x3, x4 = flux(2, W2) - flux(2, phot2), flux(3, W3) - flux(3, phot3), flux(4, W4) - flux(4, phot3)
e2 = flux(2, W2) * np.hypot(s12, 0.02) * 0.921
e3 = np.hypot(flux(3, W3) * 0.031 * 0.921, flux(3, phot3) * mad(c13) * 0.921)
e4 = flux(4, W4) * E_W4 * 0.921
print(f"excess flux mJy: W2 {x2:.2f}+-{e2:.2f}, W3 {x3:.2f}+-{e3:.2f}, W4 {x4:.2f}+-{e4:.2f}")

# 2. SPHEREx: stellar spectrum from the running median of 14 control stars, one constant and one slope term
S = {}
for r in rows("spherex_photometry.csv"):
    S.setdefault(r["star"], []).append([float(r[k]) for k in ("wavelength_um", "flux_mjy", "error_mjy")])
for n, v in S.items():
    v = np.array(v)
    S[n] = v[(v[:, 2] < 0.25 * v[:, 1]) & (v[:, 0] < 5.01)].T
GRID = np.r_[np.arange(0.76, 2.4, 0.03), np.arange(2.4, 5.02, 0.06)]
design = lambda l: np.c_[np.ones(l.size), l**-1.7]


def star_model(name, cut=3.0):
    ctrl = [(S[n][0], np.log(S[n][1] / bb(S[n][0], 5600.0))) for n in S if n not in (name, "target")]
    tmpl = np.zeros(GRID.size)

    def fit(l, r):
        y = r - np.interp(l, GRID, tmpl)
        w = l < cut
        for _ in range(6):
            p = np.linalg.lstsq(design(l)[w], y[w], rcond=None)[0]
            z = y - design(l) @ p
            w = (l < cut) & (abs(z) < 3 * mad(z[w]) + 3 * abs(np.median(z[w])))
        return p

    for _ in range(8):
        z = np.concatenate([r - design(l) @ fit(l, r) for l, r in ctrl])
        l_all = np.concatenate([l for l, _ in ctrl])
        near = [abs(np.log(l_all / g)) < 0.025 for g in GRID]
        t = np.array([np.median(z[k]) if k.sum() > 4 else np.nan for k in near])
        ok = np.isfinite(t)
        tmpl = np.interp(GRID, GRID[ok], t[ok])
    l, f, _ = S[name]
    p = fit(l, np.log(f / bb(l, 5600.0)))
    return l, f, bb(l, 5600.0) * np.exp(np.interp(l, GRID, tmpl) + design(l) @ p)


BANDS = [(0.8, 1.2), (1.2, 1.7), (1.7, 2.35), (2.4, 3.0), (3.82, 4.1), (4.1, 4.42), (4.42, 4.7), (4.7, 5.01)]
out, model = {}, None
for n in S:
    l, f, m = star_model(n)
    x = f / m - 1
    line = []
    for a, b in BANDS:
        y = x[(l >= a) & (l < b)]
        if y.size < 2:
            line.append((np.nan, np.nan))
            continue
        y = y[abs(y - np.median(y)) < 3.5 * max(mad(y), 0.01)]
        line.append((y.mean(), max(y.std(ddof=1) if y.size > 1 else 0.05, 0.01) / y.size**0.5))
    out[n] = np.array(line)
    if n == "target":
        model = np.array([np.median(m[(l >= a) & (l < b)]) for a, b in BANDS])
ctrl = np.array([out[n][:, 0] for n in out if n != "target"])
sd = np.nanstd(ctrl, axis=0, ddof=1)
t, err = out["target"][:, 0], np.hypot(out["target"][:, 1], sd)
cen = np.array([(a + b) / 2 for a, b in BANDS])
print(f"SPHEREx controls {len(ctrl)}, target measurements {S['target'].shape[1]}")
for j in range(len(BANDS)):
    print(f"  {cen[j]:.2f} um: excess {100 * t[j]:+5.1f} +- {100 * err[j]:.1f} %, "
          f"controls {100 * np.nanmin(ctrl[:, j]):+.1f} to {100 * np.nanmax(ctrl[:, j]):+.1f} %")
long_ = slice(4, None)
print(f"mean excess 3.8-5 um: target {100 * t[long_].mean():.1f} %, "
      f"highest control {100 * np.nanmax(np.nanmean(ctrl[:, long_], axis=1)):.1f} %")
U = ctrl[:, long_]
U = U[np.isfinite(U).all(axis=1)]
C = np.cov(U.T)
C = 0.8 * C + 0.2 * np.diag(np.diag(C)) + np.diag(out["target"][long_, 1] ** 2)
I = np.linalg.inv(C) * (len(U) - 4 - 2) / (len(U) - 1)
print(f"SPHEREx alone, no excess, correlated errors ({len(U)} controls): chi2 {t[long_] @ I @ t[long_]:.1f} for 4 bands")

# 3. One blackbody through SPHEREx, W2, W3 and W4 (errors treated as independent)
lam = np.r_[cen[long_], 4.6, 11.56, 22.09]
y = np.r_[(t * model)[long_], x2, x3, x4]
e = np.r_[(err * model)[long_], e2, e3, e4]
fit = []
for T in range(200, 1500, 5):
    b = bb(lam, T)
    a = (b * y / e**2).sum() / (b * b / e**2).sum()
    fit.append((((y - a * b) ** 2 / e**2).sum(), T, a))
fit = np.array(fit)
best = fit[fit[:, 0].argmin()]
r68, r95 = (fit[fit[:, 0] < best[0] + d, 1] for d in (1, 4))
a_star = flux(2, phot2) / bb(4.6, TEFF)
print(f"blackbody {best[1]:.0f} K (68% {r68.min():.0f}-{r68.max():.0f}, 95% {r95.min():.0f}-{r95.max():.0f}), "
      f"chi2 {best[0]:.1f} for {len(y) - 2} dof")
print(f"L_IR/L {best[2] * best[1]**4 / (a_star * TEFF**4):.4f}, blackbody radius "
      f"{(278.5 / best[1])**2 * RADIUS * (TEFF / 5772)**2:.2f} au")

# 4. Unrelated AllWISE sources that could imitate the excess (2 sigma limits)
mag = lambda band, mjy: -2.5 * np.log10(mjy / 1e3 / ZERO[band])
hi, lo, m3, l4 = mag(2, x2 + 2 * e2), mag(2, x2 - 2 * e2), mag(3, x3), mag(4, x4 + 2 * e4)
F = rows("allwise_fields.csv")
val = lambda r, k: float(r[k]) if r[k] else np.nan
hit = [r for r in F if float(r["ext_flag"]) == 0 and hi < val(r, "w2") < lo and abs(val(r, "w3") - m3) < 0.35 and val(r, "w4") > l4]
area = len({r["field"] for r in F}) * np.pi * 1.2**2
ex = [len(hit) / area * np.pi * s**2 / 3600**2 * N_SEARCH for s in (1.0, 1.5)]
print(f"background: needs W2 {hi:.2f}-{lo:.2f}, W3 near {m3:.2f}; {len(hit)} sources in {area:.1f} deg2; "
      f"expected in the whole search {ex[0]:.3f} (1 arcsec) to {ex[1]:.3f} (1.5 arcsec)")
