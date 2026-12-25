#!/usr/bin/env python3
"""Recompute the headline numbers of the three-system finding from the CSV files beside this script.

    python3 verify.py      (needs NumPy; about one second; exit status 0 only if every check passes)

Recomputed here: chi-square values, eclipse dates and ranges, floor flux, interferometric and Gaia
fit quality, position predictions, and infrared significances. Quoted as published by the full
analysis, not resampled here: orbital-element uncertainties, companion mass, and dust temperatures.
"""
import csv, datetime, json, math, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
FAILED = []


def rows(name):
    with open(HERE / name, newline="") as fh:
        return list(csv.DictReader(fh))


def col(table, key):
    return np.array([float(r[key]) for r in table])


def check(label, value, expected, tol, fmt="{:.2f}"):
    ok = abs(value - expected) <= tol
    print(("PASS  " if ok else "FAIL  ") + f"{label}: " + fmt.format(value) + " (quoted " + fmt.format(expected) + ")")
    if not ok:
        FAILED.append(label)


def date(mjd):
    return (datetime.date(1858, 11, 17) + datetime.timedelta(days=int(math.floor(mjd)))).isoformat()


cat = {r["object"]: r for r in rows("catalog.csv")}
check("systems in catalog", len(cat), 3, 0, "{:.0f}")

# ---------------------------------------------------------------- A: recurring dust occultation
def dust(t, P, T0, lw, lA, lt, kw, floor, infrared):
    w, tau = math.exp(lw), math.exp(lt)
    x = (t - T0 + 0.35 * P) % P - 0.35 * P
    A = math.exp(lA) * np.exp(-np.maximum(x, -3 * w) / tau) / (1 + np.exp(-np.clip(x / w, -50, 50)))
    return np.where(infrared, 10 ** (-0.4 * kw * A), floor + (1 - floor) * 10 ** (-0.4 * A))


phot = [r for r in rows("cena_photometry.csv") if r["flag"] == "ok"]
t, F, e = col(phot, "mjd"), col(phot, "F"), col(phot, "e")
ir = np.array([r["band"] in ("W1", "W2") for r in phot])
fits = rows("cena_fits.csv")
KEYS = ["P_d", "T0_mjd", "ln_w", "ln_A0", "ln_tau", "kW", "floor"]
par = np.array([[float(r[k]) for k in KEYS] for r in fits])
best = par[0]
check("A points fitted", len(phot), 310, 0, "{:.0f}")
chi2 = float((((F - dust(t, *best, ir)) / e) ** 2).sum())
check("A periodic chi2", chi2, 463.2, 0.1, "{:.1f}")
check("A period (d)", best[0], float(cat["A"]["period_d"]), 0.01)

q = json.loads((HERE / "cena_timing_fit.json").read_text())
cyc = np.floor((t - best[1] + 0.35 * best[0]) / best[0]).astype(int)
shift = np.select([cyc == 0, cyc == 2, cyc == 4], [q["shift_ecl1_d"], q["shift_ecl3_d"], q["shift_ecl5_d"]], 0.0)
chi2t = float((((F - dust(t - shift, best[0], q["T0_mjd"], q["ln_w"], q["ln_A0"], q["ln_tau"], q["kW"], q["floor"], ir)) / e) ** 2).sum())
check("A chi2 gain from eclipse shifts", chi2 - chi2t, 35.0, 0.1, "{:.1f}")
check("A eclipse-5 delay (d)", q["shift_ecl5_d"], 25.5, 0.05, "{:.1f}")

fl = [r for r in phot if r["src"] == "VST" and r["band"] == "i" and float(r["F"]) < 0.1]
wt = 1 / col(fl, "e") ** 2
check("A optical floor (%)", 100 * float((wt * col(fl, "F")).sum() / wt.sum()), 3.67, 0.005)

grid = np.arange(61350.0, 61650.0, 0.05)


def ingress(p):
    f = dust(grid, *p, False)
    i = np.flatnonzero(f < 0.5)
    return grid[i[0]] if len(i) else np.nan


t50 = ingress(best)
check("A eclipse-6 half-light ingress (MJD)", t50, float(cat["A"]["ref_epoch_mjd"]), 0.3)
boot = np.array([ingress(p) for p in par[1:]])
lo, hi = np.nanpercentile(boot, [2.5, 97.5])
print(f"      periodic ingress {date(t50)}; bootstrap 95% range {date(lo)} to {date(hi)}; with eclipse-5 delay {date(t50 + q['shift_ecl5_d'])}")
check("A 95% range start (MJD of 2027-02-12)", lo, 61448.5, 1.0, "{:.1f}")
check("A 95% range end (MJD of 2027-04-22)", hi, 61517.5, 1.0, "{:.1f}")
x = np.arange(-300, 1000, 0.25)
f = dust(x + best[1], *best, False)
check("A half-light width (d)", float((f < 0.5).sum() * 0.25), 356, 1.0, "{:.0f}")

# ---------------------------------------------------------------- B: 18 Peg
b = json.loads((HERE / "peg18_bestfit.json").read_text())
MAS = math.pi / 648e6


def companion(tt):
    """Offset of the companion from the primary (east, north) in mas."""
    a = ((b["M1"] + b["M2"]) * (b["P"] / 365.25) ** 2) ** (1 / 3) * b["plx"]
    M = 2 * np.pi * (((np.asarray(tt, float) - b["T0"]) / b["P"] + 0.5) % 1 - 0.5)
    E = M + b["e"] * np.sin(M)
    for _ in range(60):
        E = E - (E - b["e"] * np.sin(E) - M) / (1 - b["e"] * np.cos(E))
    X, Y = np.cos(E) - b["e"], math.sqrt(1 - b["e"] ** 2) * np.sin(E)
    i, w, O = (math.radians(b[k]) for k in ("i", "w1", "Om"))
    c, s = math.cos, math.sin
    A = c(w) * c(O) - s(w) * s(O) * c(i); B = c(w) * s(O) + s(w) * c(O) * c(i)
    G = -s(w) * c(O) - c(w) * s(O) * c(i); H = -s(w) * s(O) + c(w) * c(O) * c(i)
    return -a * (B * X + H * Y), -a * (A * X + G * Y)


pio = rows("peg18_pionier.csv")
night = np.array([r["night"] for r in pio]); is_cp = np.array([r["type"] == "CP" for r in pio]); rec = col(pio, "record")
lam, dl, y, err, mjd = (col(pio, k) for k in ("lambda_m", "dlambda_m", "value", "error", "mjd"))
u1, v1, u2, v2 = (col(pio, k) for k in ("u1_m", "v1_m", "u2_m", "v2_m"))
U, V = np.array([u1, u2, -u1 - u2]) * MAS / lam, np.array([v1, v2, -v1 - v2]) * MAS / lam
z = np.pi * np.hypot(U, V) * 0.147                                       # primary: uniform disk, 0.147 mas
disk = 1 - z ** 2 / 8 + z ** 4 / 192 - z ** 6 / 9216                    # series for 2 J1(z)/z


def pionier_chi2(flux):
    total = 0.0
    for n in sorted(set(night)):
        ex, ny = companion(np.median(mjd[night == n]))
        ph = U * ex + V * ny
        vis = (disk + flux * np.exp(-2j * np.pi * ph) * np.sinc(dl / lam * ph)) / (1 + flux)
        model = np.where(is_cp, np.degrees(np.angle(vis[0] * vis[1] * vis[2])), np.abs(vis[0]) ** 2)
        for k in np.unique(rec[night == n]):
            j = np.flatnonzero((night == n) & (rec == k))
            if is_cp[j[0]]:
                C = (np.diag(err[j] ** 2 + 0.3 ** 2) + 0.5 ** 2) * 4 / 3
            else:
                C = np.diag(err[j] ** 2 + 0.03 ** 2 + (0.02 * y[j]) ** 2) + 0.04 ** 2 * np.outer(y[j], y[j])
            r = y[j] - model[j]
            total += float(r @ np.linalg.solve(C, r))
    return total


check("B PIONIER terms", len(pio), 480, 0, "{:.0f}")
check("B chi2 single star", pionier_chi2(0.0), 826, 0.6, "{:.1f}")
check("B chi2 joint orbit", pionier_chi2(b["fH"] / 100), 172, 0.6, "{:.1f}")

worst = 0.0
for r in rows("peg18_positions.csv"):
    g = {k: float(v) for k, v in r.items() if k != "epoch"}
    cov = lambda a, c, rho: np.array([[a * a, rho * a * c], [rho * a * c, c * c]])
    d = np.array([g["east_mas"] - g["pred_east"], g["north_mas"] - g["pred_north"]])
    worst = max(worst, float(d @ np.linalg.solve(cov(g["s_east"], g["s_north"], g["rho"]) + cov(g["pred_s_east"], g["pred_s_north"], g["pred_rho"]), d)))
check("B worst chi2 of five Gaia-plus-velocity predictions (2 dof)", worst, 4.4, 0.06, "{:.1f}")

g = [r for r in rows("peg18_gaia_transits.csv") if r["used"] == "1"]
tm, ab, ef, th, pf = (col(g, k) for k in ("mjd_bary", "abscissa_mas", "error_formal_mas", "scan_angle_rad", "parallax_factor"))
es = np.array([float(r["error_scatter_mas"] or 0) for r in g])
sig = np.hypot(np.fmax(ef, es), b["s_gaia"])
sn, cs, yr = np.sin(th), np.cos(th), (tm - 57936.4) / 365.25
lin = np.c_[sn, cs, yr * sn, yr * cs]


def gaia_rms(with_orbit):
    ex, ny = companion(tm)
    fg = b["fG"] / 100
    k = -(b["M2"] / (b["M1"] + b["M2"]) - fg / (1 + fg)) if with_orbit else 0.0
    r = ab - b["plx"] * pf - k * (ex * sn + ny * cs)
    c, *_ = np.linalg.lstsq(lin / sig[:, None], r / sig, rcond=None)
    return float(np.std(r - lin @ c))


check("B Gaia DR4 transits", len(g), 85, 0, "{:.0f}")
check("B Gaia scatter with orbit (mas)", gaia_rms(True), 0.07, 0.005)
print(f"      Gaia scatter without the orbit: {gaia_rms(False):.2f} mas")

# ---------------------------------------------------------------- C: infrared brightening
diff = rows("w2_difference_photometry.csv")
for band, dq, zq in (("W2", 23.74, 13.70), ("W1", -8.05, -5.20)):
    s = [r for r in diff if r["band"] == band]
    ev = [float(r["df_2star_A"]) for r in s if r["is_event"] == "True"][0]
    ctl = np.array([float(r["df_2star_A"]) for r in s if r["is_event"] != "True"])
    check(f"C {band} flux change (%)", 100 * ev, dq, 0.006)
    check(f"C {band} significance over 10 control visits", (ev - ctl.mean()) / ctl.std(ddof=1), zq, 0.006)
    if band == "W2":
        ev2 = ev
ctl = [float(r["df_w2_frac"]) for r in rows("w2_field_controls.csv") if r["is_event_visit"] != "True"]
check("C field-star controls", len(ctl), 180, 0, "{:.0f}")
check("C controls exceeding the target", sum(c >= ev2 for c in ctl), 0, 0, "{:.0f}")
ex = rows("w2_exposures.csv")
clean = [r for r in ex if r["cc_flags"].zfill(4)[1] == "0"]
check("C clean exposures brighter than baseline", sum(float(r["dw2_cat"]) < 0 for r in clean), 25, 0, "{:.0f}")
check("C clean exposures", len(clean), 25, 0, "{:.0f}")
opt = rows("w2_optical_eclipse.csv")
dim = [(float(r["mjd"]), float(r["dmag"]), r["survey"]) for r in opt if float(r["dmag"]) > 0.3 and float(r["mjd"]) < 58340]
quiet = max(float(r["mjd"]) for r in opt if float(r["mjd"]) < dim[0][0])
check("C deepest optical point (mag)", max(d[1] for d in dim), 4.88, 0.006)
print(f"      optical dimming first seen {date(dim[0][0])} (still quiet {date(quiet)}); last point fainter by 0.3 mag {date(dim[-1][0])}")
near = min((r for r in opt if r["survey"] == "Gaia_G"), key=lambda r: abs(float(r["mjd"]) - 58257.766))
check("C Gaia G depth during the infrared visit (mag)", float(near["dmag"]), 2.76, 0.005)

print("\nALL CHECKS PASSED" if not FAILED else f"\nFAILED: {FAILED}")
sys.exit(bool(FAILED))
