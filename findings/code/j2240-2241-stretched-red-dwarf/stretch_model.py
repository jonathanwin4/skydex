#!/usr/bin/env python3
"""How high are the two humps of a star stretched by a dark companion? Circular orbit, star turning in step, Roche geometry,
linear limb darkening 0.6 and brightness ~ gravity^0.35 (red light, cool star). Prints half of peak to trough of the double
hump in percent. Needs numpy; about a minute.   python3 stretch_model.py"""
import numpy as np

P, MASS = 0.14763802, 0.21
nt, nph = 24, 48
mu, wm = np.polynomial.legendre.leggauss(nt)
ph = (np.arange(nph) + .5) * 2 * np.pi / nph
MU, PH = np.meshgrid(mu, ph, indexing="ij")
W = np.repeat(wm[:, None], nph, 1) * 2 * np.pi / nph
X, Y, Z = np.sqrt(1 - MU ** 2) * np.cos(PH), np.sqrt(1 - MU ** 2) * np.sin(PH), MU


def apart(m, p=P):
    return 4.2083 * (m * p ** 2) ** (1 / 3)


def lobe(q):
    x = q ** (1 / 3)
    return .49 * x * x / (.6 * x * x + np.log(1 + x))


def inner_point(Q):
    a, b = 1e-3, 1 - 1e-3
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if -1 / x ** 2 + Q * (1 / (1 - x) ** 2 - 1) + (1 + Q) * x < 0 else (a, x)
    return x


def surface(size, Q):
    lo, hi, top = .5 / size, 3 / size + 3 * Q, inner_point(Q)
    for _ in range(50):
        c = (lo + hi) / 2
        a, b = np.full(X.shape, 1e-3), np.full(X.shape, top)
        for _ in range(40):
            r = (a + b) / 2
            up = 1 / r + Q * (1 / np.sqrt(1 - 2 * r * X + r * r) - r * X) + (1 + Q) / 2 * r * r * (X ** 2 + Y ** 2) > c
            a, b = np.where(up, r, a), np.where(up, b, r)
        lo, hi = (c, hi) if ((r ** 3 * W).sum() / 4 / np.pi) ** (1 / 3) > size else (lo, c)
    return r


def humps(radius, mass, companion, tilt, u=.6, y=.35):
    Q, size = companion / mass, radius / apart(companion + mass)
    r = surface(size, Q)
    x, yy, z = r * X, r * Y, r * Z
    d = np.sqrt((1 - x) ** 2 + yy ** 2 + z ** 2)
    gx = -x / r ** 3 + Q * ((1 - x) / d ** 3 - 1) + (1 + Q) * x
    gy, gz = -yy / r ** 3 - Q * yy / d ** 3 + (1 + Q) * yy, -z / r ** 3 - Q * z / d ** 3
    g = np.sqrt(gx ** 2 + gy ** 2 + gz ** 2)
    nx, ny, nz = -gx / g, -gy / g, -gz / g
    area = r * r * W / (nx * X + ny * Y + nz * Z)
    flux, i = [], np.radians(tilt)
    for p in np.arange(24) / 24 * 2 * np.pi:
        m = nx * np.cos(p) * np.sin(i) + ny * np.sin(p) * np.sin(i) + nz * np.cos(i)
        flux.append((g ** y * area * m * (1 - u + u * m))[m > 0].sum())
    f = np.array(flux) / np.mean(flux)
    return 100 * abs(np.fft.rfft(f)[2]) / 12


if __name__ == "__main__":
    print("size of the red star that gives humps of 5.0%, as in red light (Sun = 1), and percent of its room filled")
    for m1 in (.4, .6, .8, 1.2):
        line = []
        for tilt in (90, 75, 60, 50):
            for r in np.arange(.22, .345, .0025):
                fill = r / apart(m1 + MASS) / lobe(MASS / m1)
                if fill > .985:
                    break
                if humps(r, MASS, m1, tilt) >= 5.0:
                    line.append(f"{tilt} deg: {r:.3f} ({100 * fill:.0f}%)")
                    break
        print(f"  companion {m1}: " + "   ".join(line) + f"   | standard size 0.24 gives {humps(.24, MASS, m1, 90):.1f}% at 90 deg")
    print(f"two equal red dwarfs of 0.148 Sun masses and 0.179 Sun radii: {humps(.179, .148, .148, 90):.1f}% edge-on, "
          f"{humps(.179, .148, .148, 62.9):.1f}% at the largest tilt without eclipses")
