"""OGLE-IV light curves to z2: the step that produced light_z2.csv.

usage: python ogle_fourier.py --cat cepF.dat --phot phot/I --parity odd|even|all --out table.csv
The selection used afterwards: s2 < 0.03, n >= 60, A1 > 0.03, gap < 0.12, 0.05 < log10 P < 1.5.

m(t) = m0 + sum_k Re[c_k exp(i k w (t-t0))],  c_k = A_k exp(i phi_k)
z_k = R_k1 exp(i(phi_k - k phi_1)) = c_k |c_1|^(k-1) / c_1^k   (independent of t0)
"""

import argparse
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd


def design(t, P, K):
    th = 2 * np.pi * np.outer(t / P, np.arange(1, K + 1))
    return np.hstack([np.ones((len(t), 1)), np.cos(th), np.sin(th)])


def lsq(t, m, e, P, K):
    X = design(t, P, K)
    W = 1 / e
    XtX = (X * W[:, None]).T @ (X * W[:, None])
    y = (X * W[:, None]).T @ (m * W)
    try:
        C = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None
    p = C @ y
    r = m - X @ p
    return p, C, r


def refine_period(t, m, e, P, K, n=3):
    for _ in range(n):
        o = lsq(t, m, e, P, K)
        if o is None:
            return P
        p, C, r = o
        k = np.arange(1, K + 1)
        a = p[1 : K + 1]
        b = p[K + 1 :]
        th = 2 * np.pi * np.outer(t / P, k)
        dm_dP = ((-a * np.sin(th) + b * np.cos(th)) * (-2 * np.pi * k * t[:, None] / P**2)).sum(1)
        X = np.hstack([design(t, P, K), dm_dP[:, None]])
        W = 1 / e
        q, *_ = np.linalg.lstsq(X * W[:, None], m * W, rcond=None)
        dP = q[-1]
        if abs(dP) > 0.01 * P:
            return P
        P = P + dP
        if abs(dP) < 1e-9 * P:
            break
    return P


def fit(t, m, e, P, Kmax=12, Kmin=3, soft=0.003, refine=True):
    t = np.asarray(t, float)
    t0 = t.mean()
    t = t - t0
    e = np.sqrt(np.asarray(e, float) ** 2 + soft**2)
    m = np.asarray(m, float)
    ok = np.ones(len(t), bool)
    K = 4
    for it in range(4):  # clip + refine
        if ok.sum() < 2 * K + 8:
            return None
        if refine:
            P = refine_period(t[ok], m[ok], e[ok], P, K)
        o = lsq(t[ok], m[ok], e[ok], P, K)
        if o is None:
            return None
        r = m - design(t, P, K) @ o[0]
        s = 1.4826 * np.median(np.abs(r[ok] - np.median(r[ok])))
        new = np.abs(r) < 4 * max(s, 0.004)
        # choose order by BIC on clipped data
        n = new.sum()
        best = None
        for k in range(Kmin, min(Kmax, (n - 8) // 2) + 1):
            oo = lsq(t[new], m[new], e[new], P, k)
            if oo is None:
                break
            rss = np.sum((oo[2] / e[new]) ** 2)
            bic = n * np.log(rss / n) + (2 * k + 1) * np.log(n)
            if best is None or bic < best[0]:
                best = (bic, k)
        if best is None:
            return None
        K = best[1]
        if (new == ok).all() and it > 0:
            break
        ok = new
    p, C, r = lsq(t[ok], m[ok], e[ok], P, K)
    dof = max(ok.sum() - len(p), 1)
    chi2 = np.sum((r / e[ok]) ** 2) / dof
    C = C * max(chi2, 1.0)
    a = p[1 : K + 1]
    b = p[K + 1 :]
    c = a - 1j * b
    A = np.abs(c)
    z = np.array([c[k - 1] * A[0] ** (k - 1) / c[0] ** k for k in range(1, K + 1)])
    # error of z_k: isotropic part, sigma(c_k)/A1 (A1, phi1 errors propagate by |z|,k|z|)
    sig = np.sqrt(0.5 * (np.diag(C)[1 : K + 1] + np.diag(C)[K + 1 :]))
    sz = np.array([np.sqrt(sig[k - 1] ** 2 + (k * A[k - 1] * sig[0] / A[0]) ** 2) / A[0] for k in range(1, K + 1)])
    th = np.linspace(0, 1, 400, endpoint=False)
    lc = np.real(sum(c[k - 1] * np.exp(2j * np.pi * k * th) for k in range(1, K + 1)))
    # phase coverage: largest gap
    ph = np.sort(((t[ok] / P) % 1))
    gap = np.max(np.diff(np.r_[ph, ph[0] + 1]))
    return dict(
        P=P,
        K=K,
        m0=p[0],
        A1=A[0],
        sA1=sig[0],
        z=z,
        sz=sz,
        n=int(ok.sum()),
        nclip=int((~ok).sum()),
        rms=float(np.std(r)),
        chi2=float(chi2),
        amp=float(np.ptp(lc)),
        gap=float(gap),
    )


ap = argparse.ArgumentParser()
ap.add_argument("--cat")
ap.add_argument("--phot")
ap.add_argument("--parity", default="all")
ap.add_argument("--out")
a = ap.parse_args()


def rd(f):
    rows = []
    for l in open(f):
        s = l.split()
        if len(s) < 3:
            continue
        try:
            rows.append([float(x) for x in s[:3]])
        except ValueError:
            pass
    return np.array(rows)


cat = []
for l in open(a.cat):
    s = l.split()
    num = int(s[0].split("-")[-1])
    if a.parity == "odd" and num % 2 == 0:
        continue
    if a.parity == "even" and num % 2 == 1:
        continue
    # fixed-format columns from README
    f = lambda i, j: (
        float(l[i - 1 : j]) if l[i - 1 : j].strip() not in ("", "-", "-9.999", "99.999", "99.99") else np.nan
    )
    cat.append((s[0], f(20, 25), f(27, 32), f(34, 44), f(69, 73), f(76, 80), f(82, 86), f(89, 93), f(95, 99)))


def job(c):
    fn = os.path.join(a.phot, c[0] + ".dat")
    if not os.path.exists(fn):
        return None
    d = rd(fn)
    if len(d) < 30:
        return None
    try:
        r = fit(d[:, 0], d[:, 1], d[:, 2], c[3])
    except Exception as ex:
        return None
    if r is None:
        return None
    o = dict(id=c[0], I=c[1], V=c[2], Pcat=c[3], ampcat=c[4], R21cat=c[5], p21cat=c[6], R31cat=c[7], p31cat=c[8])
    for k in ("P", "K", "m0", "A1", "sA1", "n", "nclip", "rms", "chi2", "amp", "gap"):
        o[k] = r[k]
    for k in range(2, 9):
        if k <= r["K"]:
            o[f"x{k}"] = r["z"][k - 1].real
            o[f"y{k}"] = r["z"][k - 1].imag
            o[f"s{k}"] = r["sz"][k - 1]
    return o


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        res = [x for x in ex.map(job, cat, chunksize=20)]
    df = pd.DataFrame([x for x in res if x])
    df.to_csv(a.out, index=False)
    print(len(cat), "in catalogue;", len(df), "fitted")
