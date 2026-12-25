#!/usr/bin/env python3
"""Two touching stars seen at different tilts: which tilt gives which swing? Needs numpy and scipy; about 30 seconds.

  python3 findings/code/v2173-cygni-swing-tripled/contact_model.py

Both stars fill one common Roche surface. Points on it shine by local gravity (darker where gravity is weaker) and are darker towards the
edge; rays towards the observer decide what is hidden. Swing = height of the wave with half the period, as in verify.py.
tilt = angle between the axis of the orbit and the line of sight: 0 = seen from above, 90 = edge-on."""
import numpy as np
from scipy.optimize import brentq


def potential(x, y, z, q):
    return 1 / np.sqrt(x * x + y * y + z * z) + q * (1 / np.sqrt((x - 1) ** 2 + y * y + z * z) - x) + (1 + q) / 2 * (x * x + y * y)


def slope(x, y, z, q):
    a = (x * x + y * y + z * z) ** 1.5
    b = ((x - 1) ** 2 + y * y + z * z) ** 1.5
    return np.array([-x / a - q * ((x - 1) / b + 1) + (1 + q) * x, -y / a - q * y / b + (1 + q) * y, -z / a - q * z / b])


class Pair:
    def __init__(self, q, fill, n=22):
        """q: mass ratio. fill: 0 = the stars just touch, 1 = the common surface starts to spill over."""
        f = lambda x: slope(x, 0.0, 0.0, q)[0]
        neck, outer, back = brentq(f, 0.05, 0.95), brentq(f, 1.05, 2.5), -brentq(f, -1.6, -0.5)
        p1, p2 = potential(neck, 0, 0, q), potential(outer, 0, 0, q)
        self.level, self.q, self.r1, self.r2 = p1 - fill * (p1 - p2), q, min(back, 0.8), min(outer - 1, 0.8)
        out = []
        for centre, side in ((0, 1), (1, -1)):
            for t in (np.arange(n) + 0.5) / n * np.pi:
                k = max(4, int(round(2 * n * np.sin(t))))
                ph = (np.arange(k) + 0.5) / k * 2 * np.pi
                d = np.array([side * np.cos(t) * np.ones(k), np.sin(t) * np.cos(ph), np.sin(t) * np.sin(ph)])
                cell = np.pi / n * np.sin(t) * 2 * np.pi / k
                r = np.linspace(0.02, 1.2, 240)[:, None]
                x = centre + r * d[0]
                v = potential(x, r * d[1], r * d[2], q) - self.level
                for i in range(k):
                    below = np.where(v[:, i] < 0)[0]
                    if not len(below) or below[0] == 0 or (((x[: below[0] + 1, i] - neck) * side) > 0).any():
                        continue                                      # the ray leaves through the neck
                    a, b = r[below[0] - 1, 0], r[below[0], 0]
                    for _ in range(24):
                        m = (a + b) / 2
                        a, b = (m, b) if potential(centre + m * d[0, i], m * d[1, i], m * d[2, i], q) > self.level else (a, m)
                    s = np.array([centre + m * d[0, i], m * d[1, i], m * d[2, i]])
                    g = slope(*s, q)
                    size = np.linalg.norm(g)
                    out.append((*s, *(-g / size), size, m * m * cell / max(-g @ d[:, i] / size, 0.05)))
        out = np.array(out).T
        self.x, self.n, self.g, self.area = out[:3], out[3:6], out[6], out[7]

    def light(self, tilt, phase, dark, edge):
        i = np.radians(tilt)
        shine = (self.g / self.g.mean()) ** dark
        res = []
        for p in 2 * np.pi * phase:
            v = np.array([np.sin(i) * np.cos(p), -np.sin(i) * np.sin(p), np.cos(i)])
            mu = v @ self.n
            k = np.where(mu > 0)[0]
            s = np.linspace(0.03, 1.7, 56)[:, None]
            x, y, z = (self.x[j, k] + s * v[j] for j in range(3))
            near = (x * x + y * y + z * z < self.r1 ** 2) | ((x - 1) ** 2 + y * y + z * z < self.r2 ** 2)
            k = k[~((potential(x, y, z, self.q) > self.level) & near).any(0)]
            res.append((shine[k] * self.area[k] * mu[k] * (1 - edge + edge * mu[k])).sum())
        return np.array(res)


if __name__ == "__main__":
    phase = np.arange(0, 1, 0.02)
    tilts = np.arange(16, 91, 2.0)
    print("mass ratio, fill, gravity darkening | tilt for swings of 0.042 (1991), 0.1205 (2019), 0.133 mag (2024) | shape number 1991, 2019, 2024 | largest swing at any tilt, whole range edge-on")
    for q in (0.07, 0.15, 0.3, 0.5, 0.73, 1.0):
        for fill in (0.05, 0.4):
            pair = Pair(q, fill)
            for dark in (0.25, 0.42):
                m = [-2.5 * np.log10(pair.light(t, phase, dark, 0.2)) for t in tilts]
                wave = lambda v, k: 4 * abs(np.mean(v * np.exp(-2j * np.pi * k * phase)))
                h = np.array([wave(v, 2) for v in m])
                r = np.array([wave(v, 4) for v in m]) / h
                top = h.argmax() + 1
                t = np.interp([0.0418, 0.1205, 0.1326], h[:top], tilts[:top])
                print(f"{q:5.2f} {fill:5.2f} {dark:5.2f} | {t[0]:4.0f} {t[1]:4.0f} {t[2]:4.0f} | " + " ".join(f"{x:5.2f}" for x in np.interp(t, tilts, r)) + f" | {h.max():.2f} {np.ptp(m[-1]):.2f}")
    print("If a third star gives part of the light: mass ratio, its share | tilt in 1991, 2019, 2024 | shape number 1991, 2019, 2024 (TESS: 0.19 in 2019, 0.21 in 2024)")
    for q in (0.15, 0.3, 0.5, 1.0):
        pair = Pair(q, 0.2)
        flux = [pair.light(t, phase, 0.35, 0.2) for t in tilts]
        for other in (0.0, 0.5, 0.65):
            m = [-2.5 * np.log10((1 - other) * v / v.mean() + other) for v in flux]
            h = np.array([wave(v, 2) for v in m])
            r = np.array([wave(v, 4) for v in m]) / h
            top = h.argmax() + 1
            t = [np.interp(s, h[:top], tilts[:top]) if s < h.max() else np.nan for s in (0.0418, 0.1205, 0.1326)]
            print(f"{q:5.2f} {other:5.2f} | {t[0]:4.0f} {t[1]:4.0f} {t[2]:4.0f} | " + " ".join(f"{x:5.2f}" for x in np.interp(t, tilts, r)))
