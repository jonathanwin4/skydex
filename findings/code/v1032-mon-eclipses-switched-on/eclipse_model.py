"""Two round stars with darkened edges on the published oval orbit: eclipse depth for a given tilt. Needs numpy.
Sizes, light ratio and orbit come from a fit to TESS sectors 6, 33, 87 and 111 in which only the tilt may change."""
import csv
from pathlib import Path
import numpy as np

R1, R2, Q_TESS, E, W = 0.1185, 0.1063, 0.665, 0.3071, np.radians(-16.1)  # radii / orbit size, light ratio, eccentricity, axis
T1, T2 = 9800.0, 9010.0                                                   # K; T1 from the 2023 study, T2 from the TESS light ratio
BANDS = {"blue": (435, .35, .32, .40, .32, 0), "visible": (550, .29, .28, .33, .28, 0), "tess": (790, .15, .22, .17, .23, .12)}
x, wx = np.polynomial.legendre.leggauss(48); x, wx = (x + 1) / 2, wx / 2
planck = lambda l, t: 1 / (l ** 5 * (np.exp(1.4388e7 / (l * t)) - 1))


def hidden(z, back, front, u1, u2):
    """Share of the back star's light hidden at centre distance z."""
    z = np.atleast_1d(z) + 1e-9; rho = back * np.sqrt(1 - (1 - x) ** 2); dr = back * (1 - x) / np.sqrt(1 - (1 - x) ** 2) * wx
    mu = np.sqrt(1 - (rho / back) ** 2); light = 1 - u1 * (1 - mu) - u2 * (1 - mu) ** 2
    c = (rho[None] ** 2 + z[:, None] ** 2 - front ** 2) / (2 * rho[None] * z[:, None])
    return (2 * np.arccos(np.clip(c, -1, 1)) * rho * light * dr).sum(1) / (np.pi * back ** 2 * (1 - u1 / 3 - u2 / 6))


def depths(tilt, band, w=W):
    """Main and second eclipse in mag. tilt = 90 is edge-on; w = angle of the orbit's long axis."""
    lam, a1, a2, b1, b2, extra = BANDS[band]
    q = Q_TESS * planck(lam, T2) / planck(lam, T1) / (planck(790, T2) / planck(790, T1)); l1 = (1 - extra) / (1 + q); l2 = 1 - extra - l1
    out = []
    for sign, light, back, front, u in ((1, l1, R1, R2, (a1, a2)), (-1, l2, R2, R1, (b1, b2))):
        nu = sign * np.pi / 2 - w + np.linspace(-.35, .35, 141); r = (1 - E ** 2) / (1 + E * np.cos(nu))
        z = r * np.sqrt(1 - (np.sin(nu + w) * np.sin(np.radians(tilt))) ** 2); out.append(-2.5 * np.log10(1 - light * hidden(z, back, front, *u).max()))
    return out


if __name__ == "__main__":
    print("tilt   blue main/second   visible   TESS")
    for i in (90, 88, 86, 85.5, 84, 83.77, 82, 80, 78, 76): print(f"{i:6.2f} " + "   ".join("%.2f/%.2f" % tuple(depths(i, b)) for b in BANDS))
    for i in (85.5, 83.77):
        d = np.array([depths(i, "blue", np.radians(a)) for a in range(0, 360, 5)]); print(f"tilt {i}, long axis pointing anywhere: the deeper of the two eclipses is never below {d.max(1).min():.2f} mag (blue)")
    worst = 0
    for r in csv.DictReader(open(Path(__file__).resolve().parent / "tipping_model.csv")):
        a = 90 - float(r["degrees_from_edge_on"]); 
        if a >= 70: worst = max(worst, *(abs(p - float(r[k])) for p, k in zip(depths(a, "blue") + depths(a, "tess"), ("main_blue", "second_blue", "main_tess", "second_tess"))))
    print(f"largest difference from tipping_model.csv: {worst:.3f} mag")
