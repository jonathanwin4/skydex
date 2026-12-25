"""Recomputes the infrared numbers quoted in this finding. Offline, needs only NumPy, runs in under a minute.
Run from anywhere: python analyze.py"""
import csv
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
P = json.loads((HERE / "target.json").read_text(encoding="utf-8"))
ZERO = {1: 309.54, 2: 171.787, 3: 31.674, 4: 8.363}    # Jy, WISE zero points
LAM = {1: 3.353, 2: 4.603, 3: 11.561, 4: 22.088}


def rows(name):
    with open(HERE / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mad(x):
    return 1.4826 * np.median(abs(x - np.median(x)))


def bb(lam, t):
    """Blackbody F_nu, arbitrary units."""
    return 1 / (lam**3 * np.expm1(14387.77 / lam / t))


def flux(band, m):
    return 1e3 * ZERO[band] * 10 ** (-0.4 * m)


def mag(band, mjy):
    return -2.5 * np.log10(max(mjy, 1e-4) / 1e3 / ZERO[band])


# 1. AllWISE (2010) excess: median of the 200 nearest stars in colour, G, W1 and absolute magnitude
W1, W2, W3, W4 = (P[k] for k in ("w1", "w2", "w3", "w4"))
c = np.array([[float(r[k]) for k in ("w1", "w2", "w3")] for r in rows("comparison_stars.csv")])
c12, c13 = c[:, 0] - c[:, 1], c[:, 0] - c[:, 2]
m12, m13, s12, s13 = np.median(c12[:200]), np.median(c13[:200]), mad(c12[:200]), mad(c13[:200])
p2, p3 = W1 - m12, W1 - m13
print(f"excess W2 {p2 - W2:.3f} mag, W3 {p3 - W3:.2f} mag; of {len(c)} nearest stars "
      f"{int((c12 >= W1 - W2).sum())} are as red in W1-W2 and {int((c13 >= W1 - W3).sum())} in W1-W3")
x2, x3 = flux(2, W2) - flux(2, p2), flux(3, W3) - flux(3, p3)
e2 = flux(2, W2) * 0.921 * np.hypot(s12, P["e_w2"])
e3 = np.hypot(flux(3, W3) * P["e_w3"] * 0.921, flux(3, p3) * s13 * 0.921)
print(f"excess flux 2010: W2 {x2:.2f}+-{e2:.2f} mJy, W3 {x3:.2f}+-{e3:.2f} mJy")

# 2. SPHEREx DR1: stellar spectrum from the running median of the control stars, one constant and one slope term
S = {}
for r in rows("spherex_photometry.csv"):
    S.setdefault(r["star"], []).append([float(r[k]) for k in ("wavelength_um", "flux_mjy", "error_mjy")])
S = {n: np.array(v).T for n, v in S.items()}
GRID = np.r_[np.arange(0.76, 2.4, 0.03), np.arange(2.4, 5.02, 0.06)]


def design(l):
    return np.c_[np.ones(l.size), l**-1.7]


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

    l_all = np.concatenate([l for l, _ in ctrl])
    near = [abs(np.log(l_all / g)) < 0.025 for g in GRID]
    for _ in range(8):
        z = np.concatenate([r - design(l) @ fit(l, r) for l, r in ctrl])
        t = np.array([np.median(z[k]) if k.sum() > 4 else np.nan for k in near])
        ok = np.isfinite(t)
        tmpl = np.interp(GRID, GRID[ok], t[ok])
    l, f, _ = S[name]
    p = fit(l, np.log(f / bb(l, 5600.0)))
    return l, f, bb(l, 5600.0) * np.exp(np.interp(l, GRID, tmpl) + design(l) @ p)


BANDS = [(0.8, 1.2), (1.2, 1.7), (1.7, 2.35), (2.4, 3.0), (3.0, 3.5), (3.5, 3.82), (3.82, 4.1), (4.1, 4.42), (4.42, 4.7), (4.7, 5.01)]
cen = np.array([(a + b) / 2 for a, b in BANDS])
out, model = {}, None
for n in S:
    l, f, m = star_model(n)
    x, line = f / m - 1, []
    for a, b in BANDS:
        y = x[(l >= a) & (l < b)]
        if y.size < 2:
            line.append((np.nan, np.nan))
            continue
        y = y[abs(y - np.median(y)) < 3.5 * max(mad(y), 0.01)]
        line.append((y.mean(), max(y.std(ddof=1) if y.size > 1 else 0.05, 0.01) / y.size**0.5))
    out[n] = np.array(line)
    if n == "target":
        model = np.array([np.median(m[k]) if (k := (l >= a) & (l < b)).any() else np.nan for a, b in BANDS])
ctrl = np.array([out[n][:, 0] for n in out if n != "target"])
sd = np.nanstd(ctrl, axis=0, ddof=1)
t, err = out["target"][:, 0], np.hypot(out["target"][:, 1], sd)
print(f"SPHEREx {P['spherex_dates']}: {len(ctrl)} controls, {S['target'].shape[1]} target measurements")
for j in range(len(BANDS)):
    print(f"  {cen[j]:.2f} um: excess {100 * t[j]:+5.1f} +- {100 * err[j]:.1f} %, "
          f"controls {100 * np.nanmin(ctrl[:, j]):+.1f} to {100 * np.nanmax(ctrl[:, j]):+.1f} %")
mean_c = np.nanmean(ctrl[:, 6:], axis=1)
mean_c = mean_c[np.isfinite(mean_c)]
print(f"mean excess 3.8-5 um: target {100 * np.nanmean(t[6:]):.1f} %, controls scatter {100 * mad(mean_c):.1f} %, highest {100 * mean_c.max():.1f} %")

# 3. Dust: one and two blackbodies. WISE is from 2010, SPHEREx from 2025/26, and the dust varies, so this is approximate
ok = np.isfinite(t) & (cen > 3)
XS, ES = (t * model)[ok], (err * model)[ok]
T1 = np.arange(300, 2000, 10.0)
chi = np.array([((XS - (b := bb(cen[ok], T)) * (b * XS / ES**2).sum() / (b * b / ES**2).sum()) ** 2 / ES**2).sum() for T in T1])
r95 = T1[chi < chi.min() + 4]
print(f"SPHEREx excess alone: {T1[chi.argmin()]:.0f} K ({r95.min():.0f}-{r95.max():.0f} K at 95 %, independent errors), chi2 {chi.min():.1f} for {ok.sum() - 2} dof")
lam, y, e = np.r_[cen[ok], LAM[3]], np.r_[XS, x3], np.r_[ES, max(e3, 0.05 * x3)]
if P["e_w4"]:
    x4 = flux(4, W4) - flux(4, p3)
    lam, y, e = np.r_[lam, LAM[4]], np.r_[y, x4], np.r_[e, flux(4, W4) * P["e_w4"] * 0.921]
else:                                                  # W4 is a 95 % upper limit
    lam, y, e = np.r_[lam, LAM[4]], np.r_[y, 0.0], np.r_[e, flux(4, W4) / 2]
lum0 = flux(2, p2) / bb(LAM[2], P["teff"]) * P["teff"] ** 4
fits = []
for hot in np.arange(400, 1501, 25.0):                  # hotter grains would evaporate
    for cold in np.arange(120, min(hot, 600), 10.0):
        A = np.c_[bb(lam, hot), bb(lam, cold)] / e[:, None]
        a = np.linalg.lstsq(A / A.max(0), y / e, rcond=None)[0] / A.max(0)
        if (a >= 0).all():
            fits.append((((y / e - A @ a) ** 2).sum(), hot, cold, (a[0] * hot**4 + a[1] * cold**4) / lum0))
fits = np.array(fits)
b = fits[fits[:, 0].argmin()]
g = fits[fits[:, 0] < b[0] + 4]
print(f"two blackbodies: {b[1]:.0f} + {b[2]:.0f} K, chi2 {b[0]:.1f} for {len(y)} points, L_IR/L {b[3]:.4f} ({g[:, 3].min():.4f}-{g[:, 3].max():.4f})")

# 4. NEOWISE 2014-2024: visit means relative to the median of 25 control stars in the same sky tile
R = rows("neowise_visits.csv")
stars = list(dict.fromkeys(r["star"] for r in R))
nv = 1 + max(int(r["visit"]) for r in R)
M, E = np.full((2, len(stars), nv), np.nan), np.full((2, len(stars), nv), np.nan)
year = np.full(nv, np.nan)
for r in R:
    i, j = stars.index(r["star"]), int(r["visit"])
    year[j] = 2000 + (float(r["mjd"]) - 51544.5) / 365.25
    for b_ in (0, 1):
        if r[f"w{b_ + 1}"]:
            M[b_, i, j], E[b_, i, j] = float(r[f"w{b_ + 1}"]), float(r[f"e_w{b_ + 1}"])
D = M - np.nanmean(M, axis=2, keepdims=True)
D -= np.nanmedian(D[:, 1:], axis=1)[:, None, :]
D -= np.nanmean(D, axis=2, keepdims=True)
rms = 1e3 * np.nanstd(D, axis=2)
for b_ in (0, 1):
    k = rms[b_, 1:]
    print(f"NEOWISE W{b_ + 1}: scatter {rms[b_, 0]:.0f} mmag, controls median {np.nanmedian(k):.1f}, highest {np.nanmax(k):.1f}; "
          f"range {1e3 * (np.nanmax(D[b_, 0]) - np.nanmin(D[b_, 0])):.0f} mmag; {np.isfinite(D[b_, 0]).sum()} visits")
F = [flux(b_ + 1, D[b_, 0] + np.nanmean(M[b_, 0])) for b_ in (0, 1)]
ok = np.isfinite(F[0]) & np.isfinite(F[1])
f1, f2 = F[0][ok], F[1][ok]


def slope(a, b):
    va, vb, cv = np.var(a), np.var(b), np.cov(a, b, bias=True)[0, 1]
    return (vb - va + np.hypot(vb - va, 2 * cv)) / (2 * cv)


rng = np.random.default_rng(1)
boot = np.percentile([slope(f1[i], f2[i]) for i in rng.integers(0, f1.size, (4000, f1.size))], [2.5, 97.5])
TT = np.arange(300, 6000, 5.0)
col = bb(LAM[2], TT) / bb(LAM[1], TT)
temp = lambda q: TT[abs(col - q).argmin()]
print(f"variable flux dF(W2)/dF(W1) {slope(f1, f2):.2f} ({boot[0]:.2f}-{boot[1]:.2f} at 95 %), r {np.corrcoef(f1, f2)[0, 1]:.2f}: "
      f"blackbody {temp(slope(f1, f2)):.0f} K ({temp(boot[1]):.0f}-{temp(boot[0]):.0f} K); starlight would give {flux(2, p2) / flux(1, W1):.2f}")
if P["flare"]:
    fl = (year > P["flare"][0]) & (year < P["flare"][1])
    for b_ in (0, 1):
        q = D[b_, 0][~fl & np.isfinite(D[b_, 0])]
        pk = np.nanmin(D[b_, 0][fl])
        dm = np.median(q) - pk
        print(f"  W{b_ + 1}: {int(np.isfinite(D[b_, 0][fl]).sum())} bright visits, peak {year[fl][np.nanargmin(D[b_, 0][fl])]:.2f}, {dm:.3f} mag = {100 * (10 ** (0.4 * dm) - 1):.0f} % above the median "
              f"of {q.size} other visits (their scatter {mad(q):.3f}, brightest {np.median(q) - q.min():.3f} mag); extra flux {flux(b_ + 1, np.nanmean(M[b_, 0]) + pk) - flux(b_ + 1, np.nanmean(M[b_, 0]) + np.median(q)):.2f} mJy")
if (HERE / "tess_sectors.csv").exists():
    for r in rows("tess_sectors.csv"):
        print(f"  TESS sector {r['sector']} ({r['year']}): {float(r['delta_mag']):+.3f} mag against sector 1, two comparison stars differ by +-{r['comparison_half_difference']}")

# 5. Unrelated AllWISE sources that could imitate the excess: W3 within 0.35 mag, W2 within 0.4 mag or 2 sigma, W4 not too bright
l4 = mag(4, flux(4, W4) - flux(4, p3) + (2 * flux(4, W4) * P["e_w4"] * 0.921 if P["e_w4"] else 0))
hi, lo, m3 = min(mag(2, x2 + 2 * e2), mag(2, x2) - 0.4), max(mag(2, x2 - 2 * e2), mag(2, x2) + 0.4), mag(3, x3)
val = lambda r, k: float(r[k]) if r[k] else np.nan
FL = rows("allwise_fields.csv")
near3 = [r for r in FL if r["ext_flag"] == "0" and abs(val(r, "w3") - m3) < 0.35]
hit = [r for r in near3 if hi < val(r, "w2") < lo and not val(r, "w4") < l4]
area = len({r["field"] for r in FL}) * np.pi * 1.2**2
up = {0: 3.0, 1: 4.74, 2: 6.30}.get(len(hit), len(hit) + 2 * len(hit) ** 0.5 + 2)
print(f"background: needs W2 {hi:.2f}-{lo:.2f}, W3 {m3:.2f}; {len(near3)} point sources at this W3, {len(hit)} also match W2 and W4, in {area:.1f} deg2; expected among "
      f"{P['n_search']} searched stars, 95 % limit: " + ", ".join(f"<{up / area * np.pi * s**2 / 3600**2 * P['n_search']:.3f} within {s} arcsec" for s in (1.0, 1.5)))
