"""Recomputes the brightness numbers quoted in this finding. Offline, needs only NumPy, runs in under a minute.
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


A, B = P["a"], P["b"]
absmag = lambda s: s["g"] + 5 * np.log10(s["parallax_dr4"]) - 10

# 1. Excess of star A. The Legacy Survey fits A and its companion B (7.7 arcsec away) separately in the WISE images
c = np.array([[float(r[k]) for k in ("g", "w1", "w2", "w3")] for r in rows("comparison_stars.csv")])[:200]
bare = {b_: A["g"] - np.median(c[:, 0] - c[:, b_]) for b_ in (1, 2, 3)}
bare[4] = bare[3]
print("bare star A from the 200 nearest stars in colour and absolute magnitude: " + ", ".join(f"W{b_} {bare[b_]:.2f}" for b_ in bare))
X = {}
for nme, m in (("A alone, Legacy", P["wise_a_deblended"]), ("A and B blended, AllWISE", P["allwise_blend"])):
    print(f"  {nme}: " + ", ".join(f"W{b_} {10 ** (0.4 * (bare[b_] - m[b_ - 1])):.1f} times" for b_ in bare))
    X[nme[0:7]] = {b_: flux(b_, m[b_ - 1]) - flux(b_, bare[b_]) for b_ in bare}
    print("    excess flux: " + ", ".join(f"W{b_} {v:.1f} mJy" for b_, v in X[nme[0:7]].items()))
b_col = np.array(P["wise_b_deblended"])
print(f"  companion B: W1-W2 {b_col[0] - b_col[1]:.2f}, W1-W3 {b_col[0] - b_col[2]:.2f}")

# 2. SPHEREx DR1: stellar spectrum from the running median of the control stars, one constant and one slope term
S = {}
for r in rows("spherex_photometry.csv"):
    S.setdefault(r["star"], []).append([float(r[k]) for k in ("wavelength_um", "flux_mjy", "error_mjy")])
S = {n: np.array(v).T for n, v in S.items()}
GRID = np.r_[np.arange(0.76, 2.4, 0.03), np.arange(2.4, 5.02, 0.06)]


def design(l):
    return np.c_[np.ones(l.size), l**-1.7]


def star_model(name, cut=2.35):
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
sd = np.array([max(mad(x[np.isfinite(x)]), 0.01) for x in ctrl.T])      # robust: one control has a corrupted exposure at 3.67 um
t, err = out["target"][:, 0], np.hypot(out["target"][:, 1], sd)
print(f"SPHEREx {P['spherex_dates']}: {len(ctrl)} controls, {S['target'].shape[1]} target measurements")
for j in range(len(BANDS)):
    print(f"  {cen[j]:.2f} um: excess {100 * t[j]:+5.1f} +- {100 * err[j]:.1f} %, "
          f"controls {100 * np.nanmin(ctrl[:, j]):+.1f} to {100 * np.nanmax(ctrl[:, j]):+.1f} %")
mean_c = np.array([np.nanmean(x) for x in ctrl[:, 6:] if np.isfinite(x).any()])
print(f"mean excess 3.8-5 um: target {100 * np.nanmean(t[6:]):.1f} %, {mean_c.size} controls scatter {100 * mad(mean_c):.1f} %, highest {100 * mean_c.max():.1f} %")

print("excess flux: " + ", ".join(f"{cen[j]:.2f} um {t[j] * model[j]:.1f}+-{err[j] * model[j]:.1f} mJy" for j in range(6, 10)) + " (both stars are inside the aperture)")

# 3. Dust as one or two blackbodies, from the WISE fluxes. Few points and several epochs, so this is a rough model
lum0 = flux(2, bare[2]) / bb(LAM[2], A["teff_dr4"]) * A["teff_dr4"] ** 4
lam = np.array([LAM[k] for k in (2, 3, 4)])
for nme, x in X.items():
    y = np.array([x[k] for k in (2, 3, 4)])
    e = np.array([0.08 * y[0] + 0.3, 0.05 * y[1], 0.13 * y[2]])
    one = min((((y - (a := (bb(lam, T) * y / e**2).sum() / (bb(lam, T) ** 2 / e**2).sum()) * bb(lam, T)) ** 2 / e**2).sum(), T, a * T**4 / lum0) for T in np.arange(200, 1000, 5.0))
    fits = []
    for hot in np.arange(400, 1501, 20.0):
        for cold in np.arange(100, min(hot, 500), 10.0):
            M_ = np.c_[bb(lam, hot), bb(lam, cold)] / e[:, None]
            a = np.linalg.lstsq(M_ / M_.max(0), y / e, rcond=None)[0] / M_.max(0)
            if (a >= 0).all():
                fits.append((((y / e - M_ @ a) ** 2).sum(), hot, cold, (a[0] * hot**4 + a[1] * cold**4) / lum0))
    fits = np.array(fits)
    g = fits[fits[:, 0] < fits[:, 0].min() + 4]
    b = fits[fits[:, 0].argmin()]
    print(f"{nme}: one blackbody {one[1]:.0f} K, chi2 {one[0]:.0f}, L_IR/L {one[2]:.2f}; two blackbodies {b[1]:.0f} + {b[2]:.0f} K, L_IR/L {b[3]:.2f} ({g[:, 3].min():.2f}-{g[:, 3].max():.2f})")

# 4. NEOWISE 2014-2024: A and B are blended in single exposures, so the controls are six similarly close pairs in the same tile
R = rows("neowise_visits.csv")
stars = list(dict.fromkeys(r["star"] for r in R))
nv = 1 + max(int(r["visit"]) for r in R)
M, E = np.full((2, len(stars), nv), np.nan), np.full((2, len(stars), nv), np.nan)
for r in R:
    i, j = stars.index(r["star"]), int(r["visit"])
    for b_ in (0, 1):
        M[b_, i, j], E[b_, i, j] = float(r[f"w{b_ + 1}"]), float(r[f"e_w{b_ + 1}"])
D = M - np.nanmean(M, axis=2, keepdims=True)
for i, n in enumerate(stars):
    sep = next(r["separation_arcsec"] for r in R if r["star"] == n)
    print(f"NEOWISE {n} (pair separation {sep} arcsec, W2 {np.nanmedian(M[1, i]):.2f}): scatter W1 {1e3 * np.nanstd(D[0, i]):.0f}, W2 {1e3 * np.nanstd(D[1, i]):.0f} mmag; "
          f"error per visit {1e3 * np.nanmedian(E[1, i]):.0f}; {np.isfinite(D[1, i]).sum()} visits; r(W1, W2) {np.corrcoef(D[0, i], D[1, i])[0, 1]:.2f}")
f1, f2 = flux(1, M[0, 0]), flux(2, M[1, 0])


def slope(a, b):
    va, vb, cv = np.var(a), np.var(b), np.cov(a, b, bias=True)[0, 1]
    return (vb - va + np.hypot(vb - va, 2 * cv)) / (2 * cv)


rng = np.random.default_rng(1)
boot = np.percentile([slope(f1[i], f2[i]) for i in rng.integers(0, f1.size, (4000, f1.size))], [2.5, 97.5])
TT = np.arange(300, 6000, 5.0)
col = bb(LAM[2], TT) / bb(LAM[1], TT)
temp = lambda q: TT[abs(col - q).argmin()]
print(f"variable flux dF(W2)/dF(W1) {slope(f1, f2):.2f} ({boot[0]:.2f}-{boot[1]:.2f} at 95 %): blackbody {temp(slope(f1, f2)):.0f} K ({temp(boot[1]):.0f}-{temp(boot[0]):.0f} K); "
      f"starlight would give {flux(2, bare[2]) / flux(1, bare[1]):.2f}; W2 range {1e3 * np.ptp(D[1, 0]):.0f} mmag = {np.ptp(f2):.1f} mJy")

# 5. Age: height of both stars above or below cluster sequences (members from Hunt & Reffert 2023; binaries are not removed)
CL = rows("cluster_stars.csv")
print(f"absolute magnitudes: A {absmag(A):.2f}, B {absmag(B):.2f}")
for n in dict.fromkeys(r["cluster"] for r in CL):
    q = [r for r in CL if r["cluster"] == n]
    av = float(q[0]["a_v"])
    colr = np.array([float(r["bp_rp"]) for r in q]) - 0.415 * av
    mag_ = np.array([float(r["g"]) + 5 * np.log10(float(r["parallax_mas"])) - 10 for r in q]) - 0.84 * av
    line = []
    for nme, s_ in (("A", A), ("B", B)):
        k = abs(colr - s_["bp_rp"]) < 0.12
        y = mag_[k] - 2.8 * (colr[k] - s_["bp_rp"])
        line.append(f"{nme} {absmag(s_) - np.median(y):+.2f} mag ({k.sum()} stars, scatter {mad(y):.2f})")
    print(f"  {n}, about {q[0]['age_myr']} Myr: " + ", ".join(line) + " (positive = fainter than the cluster)")

# 6. TESS: rotation period from hourly means, and the position of the signal in the pixels
T = rows("tess_hourly.csv")
freq = np.linspace(0.08, 3, 5841)
for sec in dict.fromkeys(r["sector"] for r in T):
    tt, fl, bg = np.array([[float(r[k]) for k in ("btjd", "flux", "background")] for r in T if r["sector"] == sec]).T
    seg = np.r_[0, np.cumsum(np.diff(tt) > 0.5)]
    mid = (tt - tt.mean()) / 10
    base = np.array([bg / bg.std()] + [col_ for g_ in np.unique(seg) for col_ in ((seg == g_) * 1.0, (seg == g_) * mid, (seg == g_) * mid**2)]).T
    Q, _ = np.linalg.qr(base)
    res = fl - Q @ (Q.T @ fl)
    share, amp = np.zeros(freq.size), np.zeros(freq.size)
    for i, w in enumerate(2 * np.pi * freq):
        C = np.c_[np.cos(w * tt), np.sin(w * tt)]
        C -= Q @ (Q.T @ C)
        co = np.linalg.lstsq(C, res, rcond=None)[0]
        share[i], amp[i] = 1 - ((res - C @ co) ** 2).sum() / (res**2).sum(), np.hypot(*co) / np.median(fl)
    i = share.argmax()
    near = lambda p_: abs(1 / freq - p_) < 0.03 * p_
    print(f"TESS sector {sec}: {tt.size} hours, strongest period {1 / freq[i]:.2f} d ({100 * share[i]:.0f} % of the variance), half-amplitude at 1.06 d {100 * amp[near(1.06)].max():.2f} %, at 2.63 d {100 * amp[near(2.63)].max():.2f} %, deepest hour {100 * res.min() / np.median(fl):.1f} %")
PX = rows("tess_pixels.csv")
pos = []
for sec in ("102", "103", "104"):
    q = np.array([[float(r[k]) for k in ("x", "y", "signal_amplitude", "error", "x_a", "y_a", "x_b", "y_b")] for r in PX if r["sector"] == sec])
    x, y, a, e, xa, ya, xb, yb = q.T
    if a[np.hypot(x - xa, y - ya) < 1].sum() < 0:
        a = -a
    best = None
    k = np.hypot(x - xa, y - ya) < 3
    for u in np.arange(-0.8, 0.81, 0.02):               # grid along the line from A to B and across it
        for v_ in np.arange(-0.8, 0.81, 0.04):
            d = np.array([xb[0] - xa[0], yb[0] - ya[0]])
            d /= np.hypot(*d)
            cx, cy = xa[0] + u * d[0] - v_ * d[1], ya[0] + u * d[1] + v_ * d[0]
            for s_ in (0.6, 0.75, 0.9):
                shape = np.exp(-((x[k] - cx) ** 2 + (y[k] - cy) ** 2) / 2 / s_**2) / e[k]
                h = (shape * a[k] / e[k]).sum() / (shape**2).sum()
                chi = ((a[k] / e[k] - h * shape) ** 2).sum()
                if best is None or chi < best[0]:
                    best = (chi, u)
    pos.append(best[1])
    print(f"  sector {sec}: the 1.06 d signal lies {best[1]:+.2f} pixels from A towards B; B is at {np.hypot(xb[0] - xa[0], yb[0] - ya[0]):.2f} pixels")
print(f"  mean {np.mean(pos):+.2f} +- {np.std(pos, ddof=1) / 3**0.5:.2f} pixels")
RO = rows("cluster_rotation.csv")
for n in ("Pleiades", "Praesepe"):
    p_ = np.array([float(r["period_d"]) for r in RO if r["cluster"] == n])
    print(f"{n}: {p_.size} stars of similar colour, periods 10/50/90 % {np.percentile(p_, [10, 50, 90]).round(1)}, {(p_ < 1.06).sum()} faster than 1.06 d")

# 7. Unrelated AllWISE point sources that could imitate the excess of A
FL = rows("allwise_fields.csv")
val = lambda r, k: float(r[k]) if r[k] else np.nan
x = X["A alone"]
m1, m2, m3 = (mag(b_, x[b_]) for b_ in (1, 2, 3))
l4 = mag(4, 1.3 * x[4])
for wd in (0.4, 0.6):
    near = [r for r in FL if abs(val(r, "w2") - m2) < wd and abs(val(r, "w3") - m3) < wd and not val(r, "w1") < m1 - wd and not val(r, "w4") < l4]
    n = sum(r["ext_flag"] == "0" for r in near)
    m = len(near)
    up = {0: 3.0, 1: 4.74, 2: 6.30, 3: 7.75, 4: 9.15}.get(n, n + 2 * n**0.5 + 2)
    dens = np.pi / 3600**2 * P["n_search"] / P["background_area_deg2"]
    print(f"background: excess W1 {m1:.2f}, W2 {m2:.2f}, W3 {m3:.2f}; {n} point sources within {wd} mag in {P['background_area_deg2']} deg2; expected within 1 arcsec among {P['n_search']} stars {n * dens:.3f} (95 % limit {up * dens:.3f}); with extended sources {m}, expected {m * dens:.3f} (95 % limit {(m + 2 * m**0.5 + 2) * dens:.3f})")
