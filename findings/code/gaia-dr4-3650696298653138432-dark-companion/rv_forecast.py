"""Radial velocity change of the visible star predicted by the astrometric orbit (sign unknown from astrometry alone).
Usage: python3 rv_forecast.py in PERIASTRON_YEAR PARALLAX_BIAS YEAR0 YEAR1 [YEAR ...]"""
import csv, json, sys
import numpy as np
import orbit

csv.field_size_limit(10**8)
d = orbit.reduce_epochs(list(csv.DictReader(open(sys.argv[1] + "/EPOCH_ASTROMETRY.csv"))))
TP, bias, years = float(sys.argv[2]) - 2017.5, float(sys.argv[3]), np.array([float(x) for x in sys.argv[4:]]) - 2017.5
w = 1 / d["s"]
k = max(1.0, orbit.fit(d)["chi2"] / (len(w) - 12))


def rv(P, e, Tp, p):
    B, G, A, F = p[5:9]
    a = orbit.campbell(B, G, A, F)[0]
    C, H = np.sqrt(max(a * a - A * A - B * B, 0)), np.sqrt(max(a * a - F * F - G * G, 0)) * (-1 if A * F + B * G > 0 else 1)
    z = []
    for h in (-1e-3, 1e-3):
        E = orbit.kepler(2 * np.pi * (((years + h - Tp) / P) % 1), e)
        z.append(C * (np.cos(E) - e) + H * np.sqrt(1 - e * e) * np.sin(E))
    return (z[1] - z[0]) / 2e-3 / (p[2] - bias) * 4.74047


R = []
for P in np.geomspace(5, 300, 50):
    for e in np.linspace(0.2, 0.99, 70):
        for Tp in np.linspace(TP - 0.4, TP + 0.4, 70):
            p, c = orbit.lsq(np.hstack([orbit.base(d), orbit.orbit_cols(d, P, e, Tp)]), d["y"], w)
            R.append((c / k, P, e, Tp, p))
c = np.array([r[0] for r in R])
W = np.exp(-(c - c.min()) / 2)
J = np.random.default_rng(1).choice(len(R), 3000, p=W / W.sum())
V = np.array([rv(*R[j][1:]) for j in J])
out = {f"{y + 2017.5:.2f}": dict(zip(("p2.5", "p16", "p50", "p84", "p97.5"), np.percentile(np.abs(V[:, n] - V[:, 0]), [2.5, 16, 50, 84, 97.5]).round(1).tolist())) for n, y in enumerate(years) if n}
json.dump({"abs_change_km_s_since": sys.argv[4], "by_year": out}, open("rv_forecast.json", "w"), indent=1)
print(out)
