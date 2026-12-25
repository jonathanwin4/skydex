"""Generalised least-squares H0 from Pantheon+SH0ES with fixed Cepheid distances and the published covariance."""
from functools import cache

import numpy as np

from hosts import DATA, pantheon

C, Q0, J0 = 299792.458, -0.55, 1.0


@cache
def _table():
    d = pantheon()
    cov = np.fromfile(DATA / "pantheon/STATSYS.cov", sep=" ")
    assert int(cov[0]) == len(d)
    keep = ((d.IS_CALIBRATOR == 1) | (d.USED_IN_SH0ES_HF == 1)).values
    return d[keep].reset_index(drop=True), cov[1:].reshape(len(d), len(d))[np.ix_(keep, keep)]


@cache
def ladder(drop=()):
    """Rows of the SH0ES fit minus the dropped CIDs, calibrator flag, linear estimator of (M, 5 log10 H0) and data vector."""
    d, cov = _table()
    use = ~d.CID.isin(drop).values
    d, cov = d[use].reset_index(drop=True), cov[np.ix_(use, use)]
    cal = (d.IS_CALIBRATOR == 1).values
    z = d.zHD.values
    dl = C * z * (1 + 0.5 * (1 - Q0) * z - (1 - Q0 - 3 * Q0**2 + J0) * z**2 / 6)
    known = np.where(cal, d.CEPH_DIST, 5 * np.log10(dl) + 25)
    A = np.column_stack([np.ones(len(d)), np.where(cal, 0.0, -1.0)])
    icov = np.linalg.inv(cov)
    G = np.linalg.solve(A.T @ icov @ A, A.T @ icov)
    return d, cal, G, d.m_b_corr.values - known


def h0(dm=0.0, drop=()):
    """H0 after adding dm (mag) to the standardised magnitudes."""
    _, _, G, y = ladder(drop)
    return 10 ** ((G @ (y + dm))[1] / 5)


def h0_error():
    G = ladder()[2]
    return h0() * np.log(10) / 5 * (G @ _table()[1] @ G.T)[1, 1] ** 0.5


if __name__ == "__main__":
    d, cal, G, _ = ladder()
    print("rows", len(d), "calibrator rows", cal.sum(), "Hubble-flow rows", (~cal).sum())
    print(f"H0 = {h0():.2f} +- {h0_error():.2f}")
    up = h0(np.where(cal, 0.01, 0.0)) - h0()
    print(f"calibrators 0.01 mag fainter: dH0 = {up:+.3f}   all SNe 0.01 mag fainter: {h0(0.01) - h0():+.4f}")
    assert abs(up / h0() - 0.01 * np.log(10) / 5) < 2e-4 and abs(h0(0.01) - h0()) < 1e-6
    w = G[1][cal]
    print("largest calibrator weights:", sorted(zip((w / w.sum()).round(3), d.CID[cal]), reverse=True)[:6])
