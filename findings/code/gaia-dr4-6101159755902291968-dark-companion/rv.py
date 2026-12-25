"""Does an astrometric orbit predict the star's radial velocities?

The orbit fixes the RV curve shape and, if the companion is dark, its amplitude.
We fit v = gamma + s * v_pred. |s| = 1 confirms orbit AND darkness; |s| > 1 means
the photocentre is diluted by light from the companion; s ~ 0 means a false orbit.
The sign of s is free (astrometry cannot tell which node is receding).
"""
import numpy as np
from orbit import T_REF, kepler


def load(rows):
    t, v, e = [], [], []
    for r in rows:
        if r["rv_validity_flag"].strip().lower() != "true" or not r["radial_velocity"].strip():
            continue
        t.append(2010 + float(r["obs_time_rv"]) / 365.25 - T_REF)
        v.append(float(r["radial_velocity"])); e.append(float(r["radial_velocity_error"]))
    return tuple(map(np.array, (t, v, e)))


def test(o, plx, t, v, e, floor=0.5):
    """o: dict from orbit.fit. plx: bias-corrected parallax (mas)."""
    if len(t) < 4:
        return None
    B, G, A, F = o["lin"][5:9]
    # line-of-sight Thiele-Innes elements from the sky-plane ones
    a, i = o["a0"], np.radians(o["inc"])
    wpO, wmO = np.arctan2(B - F, A + G), np.arctan2(-B - F, A - G)
    w = (wpO + wmO) / 2
    C, H = a * np.sin(w) * np.sin(i), a * np.cos(w) * np.sin(i)
    E = kepler(2 * np.pi * (((t - o["Tp"]) / o["P"]) % 1), o["e"])
    n = 2 * np.pi / o["P"] / (1 - o["e"] * np.cos(E))
    pred = 4.74047 / plx * n * (-C * np.sin(E) + H * np.sqrt(1 - o["e"]**2) * np.cos(E))
    s = np.hypot(e, floor)
    M = np.array([np.ones_like(t), pred]).T / s[:, None]
    cov = np.linalg.inv(M.T @ M)
    p = cov @ M.T @ (v / s)
    chi1 = np.sum(((v - p[0]) / s - p[1] * pred / s) ** 2)
    c0 = np.sum(v / s**2) / np.sum(1 / s**2)
    return dict(n=len(t), scale=abs(p[1]), scale_err=np.sqrt(cov[1, 1]),
                chi2_const=np.sum(((v - c0) / s) ** 2), chi2_orbit=chi1,
                pred_span=np.ptp(pred), obs_span=np.ptp(v), gamma=p[0])
