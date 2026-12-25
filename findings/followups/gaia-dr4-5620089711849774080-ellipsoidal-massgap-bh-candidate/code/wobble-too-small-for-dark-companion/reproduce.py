#!/usr/bin/env python3
"""Is the wobble of Gaia DR4 5620089711849774080 big enough for a dark companion?

    python3 reproduce.py DATA_DIR        (numpy, scipy; matplotlib for the figure)

Downloads public Gaia DR4 epoch data once into DATA_DIR. Writes results.json and figure.webp
next to this script's outputs in DATA_DIR. controls.csv holds the control sample, measured with test A.
"""
import csv, io, json, os, sys, time, urllib.parse, urllib.request, zipfile
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
# Gaia DR4 catalogue values: period (d), e, Tp (d from J2017.5), K1, its error (km/s), parallax, its error (mas)
STARS = {"5620089711849774080": None, "6081751760764752640": None}   # target, Gaia BH4
csv.field_size_limit(10**8)


def get(url, data=None):
    for k in range(9):
        try:
            return urllib.request.urlopen(url, data, timeout=120).read()
        except Exception as e:
            err = e; time.sleep(min(60, 4 * 2**k))
    raise RuntimeError(f"{url}: {err}")


def catalogue(D):
    f = os.path.join(D, "catalogue.csv")
    if not os.path.exists(f):
        q = ("SELECT n.source_id,n.period,n.eccentricity,n.t_periastron,n.semi_amplitude_primary,"
             "n.semi_amplitude_primary_error,g.parallax,g.parallax_error FROM gaiadr4.nss_two_body_orbit n "
             "JOIN gaiadr4.gaia_source g ON g.source_id=n.source_id WHERE n.semi_amplitude_primary IS NOT NULL "
             "AND n.source_id IN (%s)" % ",".join(STARS))
        open(f, "wb").write(get("https://gea.esac.esa.int/tap-server/tap/sync", urllib.parse.urlencode(
            dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q)).encode()))
    return {r["source_id"]: [float(r[c]) for c in ("period", "eccentricity", "t_periastron", "semi_amplitude_primary",
            "semi_amplitude_primary_error", "parallax", "parallax_error")] for r in csv.DictReader(open(f))}


def epoch(i, product, D):
    f = os.path.join(D, f"{i}_{product}.csv")
    if not os.path.exists(f):
        z = zipfile.ZipFile(io.BytesIO(get("https://gea.esac.esa.int/data-server/data?" + urllib.parse.urlencode(dict(
            ID=f"Gaia DR4 {i}", RETRIEVAL_TYPE=product, RELEASE="Gaia DR4", DATA_STRUCTURE="DATAMODEL_STANDARD",
            FORMAT="csv", USE_ZIP_ALWAYS="true")))))
        open(f, "wb").write(z.read([n for n in z.namelist() if product in n and n.endswith(".csv")][0]))
    return list(csv.DictReader(open(f)))


T_REF = 2017.5
OBMT_MIN = 34312712497959428           # start of good data
TOO_CLOSE = 3.6e12 * 5.9 * 106.5 / 360  # ns; double detections


def _arr(s, kind=float):
    out = []
    for x in s.strip("() ").split(","):
        x = x.strip()
        if kind is bool:
            out.append(x.lower() == "true")
        else:
            out.append(float(x) if x and x.lower() not in ("null", "nan", "none") else np.nan)
    return np.array(out)


def reduce_epochs(rows):
    """Filter CCD data and bin per transit. Returns dict of arrays, or None."""
    obmt_all = np.sort([(int(r["transit_id"]) >> 17) * 204800 for r in rows])
    keep = []
    for r in rows:
        obmt = (int(r["transit_id"]) >> 17) * 204800
        if obmt < OBMT_MIN or r["blended"].strip().lower() == "true":
            continue
        if np.sum(np.abs(obmt_all - obmt) < TOO_CLOSE) > 1:
            continue
        g = float(r["g_mag"]) if r["g_mag"].strip() else np.nan
        if g > 13.3 and r["g_class"].strip() == "0":
            continue
        y, s = _arr(r["centroid_pos_al"])[1:10], _arr(r["centroid_pos_error_al"])[1:10]
        t, psi = _arr(r["obs_time_tcb"])[1:10], _arr(r["scan_pos_angle"])[1:10]
        fl = np.nan_to_num(_arr(r["ccd_proc_flags"])[1:10], nan=-1).astype(int)
        gate = np.nan_to_num(_arr(r["gates"])[1:10], nan=0).astype(int) & 0x0F
        ok = np.isin(fl, [0, 8192])
        g4 = gate == 4
        ok |= g4 & (fl == 832)
        ok[0] |= g4[0] and fl[0] in (9024, 9040)
        ok &= np.isfinite(y) & np.isfinite(s) & (s > 0)
        if ok.sum() >= 5:
            keep.append((r, y[ok], s[ok], t[ok], psi[ok]))
    if len(keep) < 12:
        return None
    med = [np.median(y) for _, y, *_ in keep]
    z = np.concatenate([(y - m) / s for (_, y, s, *_), m in zip(keep, med)])
    disp = 1.4826 * np.median(np.abs(z))
    out = []
    for (r, y, s, t, psi), m in zip(keep, med):
        ok = np.abs((y - m) / s) <= 3 * disp
        if ok.sum() < 5:
            continue
        w = 1 / s[ok] ** 2
        mean = np.sum(w * y[ok]) / w.sum()
        # floor: within-transit scatter can exceed the formal errors
        infl = max(1.0, np.sqrt(np.sum(w * (y[ok] - mean) ** 2) / (ok.sum() - 1)))
        p = np.radians(psi[ok])
        out.append((2010 + (np.sum(w * t[ok]) / w.sum() + float(r["obs_time_bary_corr"])) / 86400e9 / 365.25,
                    mean, infl / np.sqrt(w.sum()),
                    np.arctan2(np.sum(w * np.sin(p)), np.sum(w * np.cos(p))),
                    float(r["parallax_factor_al"])))
    if len(out) < 12:
        return None
    t, y, s, psi, f = np.array(sorted(out)).T
    return dict(t=t - T_REF, y=y, s=s, psi=psi, f=f)


def base(d, order=1):
    """Single star (5 params); order 2 adds acceleration (7), 3 adds jerk (9)."""
    S, C, t = np.sin(d["psi"]), np.cos(d["psi"]), d["t"]
    cols = [S, C, d["f"]]
    for k in range(1, order + 1):
        cols += [S * t**k, C * t**k]
    return np.array(cols).T


def kepler(M, e):
    E = M + e * np.sin(M) * (1 + e * np.cos(M))
    for _ in range(30):
        dE = (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        E -= np.clip(dE, -1, 1)
        if np.max(np.abs(dE)) < 1e-11:
            break
    return E


def orbit_cols(d, P, e, Tp):
    """Columns for Thiele-Innes B, G, A, F. P and Tp in years."""
    E = kepler(2 * np.pi * (((d["t"] - Tp) / P) % 1), e)
    X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    S, C = np.sin(d["psi"]), np.cos(d["psi"])
    return np.array([S * X, S * Y, C * X, C * Y]).T


def lsq(A, y, w):
    p, *_ = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)
    return p, float(np.sum(((y - A @ p) * w) ** 2))


def campbell(B, G, A, F):
    u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
    a = np.sqrt(u + np.sqrt(max((u + v) * (u - v), 0)))
    return a, np.degrees(np.arccos(np.clip(v / a**2, -1, 1)))


def anom(t, P, e, tp):
    """True anomaly; t in years, P and tp in days, all from J2017.5."""
    E = kepler(2 * np.pi * (((t * 365.25 - tp) / P) % 1), e)
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))


def amin(P, K, e, plx):
    return K * P * 86400 * np.sqrt(1 - e * e) / (2 * np.pi) / 1.495978707e8 * plx


def test_a(d, P, e, tp, K, eK, plx, eplx, n=20000):
    """Period, e, Tp fixed; size and all orientation angles free (fixed before any candidate was seen)."""
    rng = np.random.default_rng(1); w = 1 / d["s"]
    O = orbit_cols(d, P / 365.25, e, tp / 365.25); A = np.hstack([base(d), O]); p, c = lsq(A, d["y"], w)
    k = np.sqrt(max(1, c / (len(w) - 9))); H = np.linalg.pinv(A * w[:, None])
    size = lambda y: campbell(*(H @ (y * w + rng.normal(0, k, len(w))))[5:9])[0]
    dark, none = [], []
    for _ in range(n):
        a = amin(P, rng.normal(K, eK), e, rng.normal(plx, eplx)); om, Om = rng.uniform(0, 2 * np.pi, 2)
        dark.append(size(O @ (a * np.array([np.cos(om) * np.sin(Om), -np.sin(om) * np.sin(Om),
                                            np.cos(om) * np.cos(Om), -np.sin(om) * np.cos(Om)]))))
        none.append(size(0 * w))
    a0, dark, none = campbell(*p[5:9])[0], np.array(dark), np.array(none)
    return dict(transits=len(w), wobble_mas=a0, dark_minimum_mas=amin(P, K, e, plx), ratio=a0 / amin(P, K, e, plx),
                p_dark=np.mean(dark <= a0), p_no_wobble=np.mean(none >= a0),
                power=np.mean(none < np.quantile(dark, .01)), red_chi2=c / (len(w) - 9))


OM = np.arange(0, 2 * np.pi, .12)
IN = np.radians(np.r_[np.arange(12, 90, 6), np.arange(90, 169, 6)])
X = np.round(np.arange(0, 1.501, .01), 2)


def test_b(d, rows, P, e, tp, plx, ninj=2000):
    """Phase taken from the epoch velocities too. X = wobble / wobble if dark. (Added after test A.)"""
    g = [(2010 + float(r["obs_time_rv"]) / 365.25 - T_REF, float(r["radial_velocity"]), np.hypot(float(r["radial_velocity_error"]), 1))
         for r in rows if r["rv_validity_flag"].strip().lower() == "true" and r["radial_velocity"].strip()]
    t, v, s = np.array(g).T
    M = lambda q: np.array([np.ones_like(t), np.cos(anom(t, *q)), np.sin(anom(t, *q))]).T
    res = lambda q: (v - M(q) @ lsq(M(q), v, 1 / s)[0]) / s
    q = least_squares(res, [P, e, tp], x_scale=[1e-4, .02, .1], bounds=([P * .99, 0, -1e5], [P * 1.01, .95, 1e5])).x
    z = lsq(M(q), v, 1 / s)[0]; K, om, e = np.hypot(z[1], z[2]), np.arctan2(-z[2], z[1]), q[1]
    nu = anom(d["t"], *q); r = (1 - e * e) / (1 + e * np.cos(nu)); u = nu + om; S, C = np.sin(d["psi"]), np.cos(d["psi"])
    U = np.array([r * (S * (np.cos(u) * np.sin(O) + np.sin(u) * np.cos(O) * np.cos(i))
                       + C * (np.cos(u) * np.cos(O) - np.sin(u) * np.sin(O) * np.cos(i))) / np.sin(i) for O in OM for i in IN])

    def curve(y, a, m=slice(None)):
        w = 1 / d["s"][m]; Q = np.linalg.qr(base(d)[m] * w[:, None])[0]; y0 = y[m] * w; y0 = y0 - Q @ (Q.T @ y0)
        A = U[:, m] * w * a; A = A - (A @ Q) @ Q.T; b, c = A @ y0, (A * A).sum(1)
        h = np.array([(y0 @ y0 - 2 * x * b + x * x * c).min() for x in X])
        return (h - h.min()) / max(1, h.min() / (len(y0) - 9))
    a, y, n = amin(q[0], K, e, plx), d["y"], len(d["y"]); c = curve(y, a); one = int(np.argmin(abs(X - 1)))
    out = dict(velocities=len(t), K1=K, best=X[c.argmin()], lo95=X[c < 3.84].min(), hi95=X[c < 3.84].max(), dchi2_dark=c[one],
               dchi2_none=c[0], dchi2_at_0p83=c[83], drop_one_min=min(curve(y, a, np.arange(n) != j)[one] for j in range(n)),
               halves=[curve(y, a, m)[one] for m in (np.arange(n) < n // 2, np.arange(n) >= n // 2)],
               parallax_minus20=curve(y, a * .8)[one])
    if ninj:
        rng = np.random.default_rng(5); inj = []
        w = 1 / d["s"]; k = np.sqrt(max(1, lsq(np.hstack([base(d), orbit_cols(d, q[0] / 365.25, e, q[2] / 365.25)]), y, w)[1] / (n - 9)))
        while len(inj) < ninj:
            x = np.degrees(np.arccos(rng.uniform(-1, 1)))
            if 25 < x < 155:
                j = len(IN) * rng.integers(len(OM)) + abs(np.degrees(IN) - x).argmin()
                inj.append(curve(U[j] * a + rng.normal(0, k, n) * d["s"], a)[one])
        out.update(injected_dark_max=max(inj), injected_n=ninj, injected_at_or_above=int(np.sum(np.array(inj) >= c[one])))
    return out, c


if __name__ == "__main__":
    D = sys.argv[1]; os.makedirs(D, exist_ok=True); cat = catalogue(D); out, cur = {}, {}
    for i in STARS:
        P, e, tp, K, eK, plx, eplx = cat[i]; d = reduce_epochs(epoch(i, "EPOCH_ASTROMETRY", D))
        b, cur[i] = test_b(d, epoch(i, "EPOCH_PARAMETERS_RVS_SINGLE", D), P, e, tp, plx, 2000 if i[0] == "5" else 0)
        out[i] = dict(test_a=test_a(d, P, e, tp, K, eK, plx, eplx), test_b=b)
    out = json.loads(json.dumps(out, default=float)); json.dump(out, open(os.path.join(D, "results.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    except ImportError:
        sys.exit()
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4)); t = list(STARS)[0]
    ctl = list(csv.DictReader(open(os.path.join(HERE, "controls.csv"))))
    for k, (kind, lab, col) in enumerate((("luminous", "35 known two-star binaries", "#8a8f98"), ("black hole", "6 ESA top-confidence black holes", "#2a5bd7"))):
        x = [float(r["ratio"]) for r in ctl if r["kind"] == kind]
        a.scatter(x, k + np.random.default_rng(0).uniform(-.15, .15, len(x)), s=22, color=col)
        a.text(0.02, k + .24, lab, color=col, fontsize=9)
    a.scatter([out[t]["test_a"]["ratio"]], [2], marker="D", s=55, color="#c8371f"); a.text(.02, 2.24, "this star", color="#c8371f", fontsize=9)
    a.axvline(1, color="k", ls="--", lw=1); a.set(xlabel="measured wobble / smallest wobble if dark", yticks=[], ylim=(-.5, 2.6), xlim=(0, 2), title="a  Wobble size (timing free)")
    b.plot(X, cur[t], color="#c8371f", label="this star"); b.plot(X, cur[list(STARS)[1]], color="#2a5bd7", label="Gaia BH4 (dark)")
    b.axvline(1, color="k", ls="--", lw=1); b.axhline(3.84, color="#8a8f98", lw=1, ls=":"); b.text(1.38, 2.2, "95%", color="#8a8f98", fontsize=9)
    b.set(ylim=(0, 35), xlim=(0, 1.5), xlabel="wobble / wobble if dark", ylabel="worse fit (delta chi2)", title="b  Timing taken from velocities"); b.legend(frameon=False, loc="upper center")
    for x in (a, b): x.spines[["top", "right"]].set_visible(False); x.title.set_fontsize(10)
    fig.tight_layout(); fig.savefig(os.path.join(D, "figure.webp"), dpi=130)
