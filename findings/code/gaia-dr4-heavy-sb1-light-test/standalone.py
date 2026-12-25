"""Recalculate every geometric diagnostic, then test the epoch predictions using external spectra."""

import numpy as np
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent


def fmass(x):
    return (
        1.036149e-7
        * x.period
        * (1 - x.eccentricity**2) ** 1.5
        * x.semi_amplitude_primary**3
    )


def ratio(x, k=0, correct=False):
    # Maximize the ratio over the whole rectangular uncertainty region, including i=90 when possible.
    sini = np.cos(
        np.deg2rad((abs(x.inclination - 90) - k * x.inclination_error).clip(lower=0))
    )
    e = x.eccentricity + k * x.eccentricity_error
    p = x.period - k * x.period_error
    K = x.semi_amplitude_primary - k * x.semi_amplitude_primary_error
    pi = x.nplx - k * x.nplxerr
    if correct:
        pi = pi - x.tentative_parallax_bias
    a = x.semi_major_axis + k * x.semi_major_axis_error
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (
            (a / pi)
            * sini
            * 2
            * np.pi
            * 149597870.7
            / (86400 * p * K * np.sqrt(1 - e**2))
        )
    return r.where((e < 1) & (pi > 0) & (p > 0) & (K > 0) & r.notna(), np.inf)


def proj(x, offset=0):
    # Gaia DR4 epoch J2017.5 in MJD. offset is in cycles.
    col = lambda key: x[key].to_numpy()[:, None]
    ecc = col("eccentricity")
    M = (
        2
        * np.pi
        * ((col("mjd") - 57936.375 - col("t_periastron")) / col("period") + offset)
    )
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = np.where(M < 0, -np.pi, np.pi)
    for i in range(20):
        E -= (E - ecc * np.sin(E) - M) / (1.0 - ecc * np.cos(E))
    assert np.max(np.abs(E - ecc * np.sin(E) - M)) < 1e-8
    nu = 2 * np.arctan2(
        np.sqrt(1 + ecc) * np.sin(E / 2), np.sqrt(1 - ecc) * np.cos(E / 2)
    )
    w = np.deg2rad(col("arg_periastron"))
    return col("center_of_mass_velocity") + col("semi_amplitude_primary") * (
        np.cos(w + nu) + ecc * np.cos(w)
    )


def report(x, label):
    print(
        label,
        len(x),
        "median ratio %.4f" % ratio(x).median(),
        "flagged for k=2,3,4,5",
        [(ratio(x, k) < 1).sum().item() for k in [2, 3, 4, 5]],
    )


def main():
    d = pd.read_csv(BASE / "orbits.csv")
    d["mf"] = fmass(d)
    print("rows", len(d), "unique", d.source_id.nunique())
    for label, x in d.groupby("sample"):
        report(x, label)
    h = d[d["sample"] == "high"].copy()
    assert h.mf.min() >= 1 and h.source_id.nunique() == len(h)
    h["R"] = ratio(h)
    h["Rmax"] = ratio(h, 3)
    h["fails"] = h.Rmax < 1
    print(
        "3-error corrected parallax",
        sum(ratio(h, 3, True) < 1),
        "missing biases",
        h.tentative_parallax_bias.isna().sum(),
    )
    print(
        "above 2",
        sum(h.mf >= 2),
        sum((h.mf >= 2) & h.fails),
        "above 3",
        sum(h.mf >= 3),
        sum((h.mf >= 3) & h.fails),
    )
    print(
        "high primary K ≥20 sigma",
        sum(h.semi_amplitude_primary >= 20 * h.semi_amplitude_primary_error),
        sum(
            h.fails & (h.semi_amplitude_primary >= 20 * h.semi_amplitude_primary_error)
        ),
    )
    print(
        "BH benchmarks",
        h.loc[h.bh_label.notna(), ["bh_label", "R", "Rmax"]].to_string(index=False),
    )
    for k in (3,):
        minf = (
            1.036149e-7
            * (h.period - k * h.period_error)
            * (1 - (h.eccentricity + k * h.eccentricity_error).clip(upper=1) ** 2)
            ** 1.5
            * (h.semi_amplitude_primary - k * h.semi_amplitude_primary_error) ** 3
        )
        print(
            "lower f still >=1",
            sum(minf >= 1),
            "of those flagged",
            sum(h.fails & (minf >= 1)),
        )
    n = h[h.phot_variable_best_class != "ECL"]
    print("Excluding ECL", len(n), "flagged", n.fails.sum())
    print(h.loc[h.bh_label.notna(), ["bh_label", "R", "Rmax", "fails"]])
    np.testing.assert_array_equal(h.fails, h.flag_k3)
    t = pd.read_csv(BASE / "external.csv")
    t = t.rename(columns={"R": "raveR"}).merge(h, how="inner", on="source_id")
    t["predicted"] = proj(t).ravel()
    t["scaled_error"] = abs(t.rv - t.predicted) / t.semi_amplitude_primary
    print(
        t[["source_id", "instr", "R", "Rmax", "rv", "predicted", "scaled_error"]]
        .round(3)
        .to_string(index=False)
    )
    # Choose one epoch per system, independently of the residual.
    t = t.assign(night=np.floor(t.mjd))
    t = (
        t.sort_values(["source_id", "night", "snr"], ascending=[True, True, False])
        .drop_duplicates("source_id")
        .copy()
    )
    strict = ((t.instr == "RAVE") & (t.specflag == "n")) | (
        (t.instr == "GALAH") & (t.specflag.astype(str).isin(["0", "0.0"]))
    )
    for label, x in [
        ("all", t),
        ("short photocentre", t[t.fails]),
        ("strict", t[strict]),
        ("strict short photocentre", t[strict & t.fails]),
        ("GALAH", t[t.instr == "GALAH"]),
    ]:
        if x.empty:
            continue
        score = int((x.scaled_error <= 0.25).sum())
        eps = np.arange(20000) / 20000.0
        err = np.abs(proj(x, eps) - x.rv.to_numpy()[:, None])
        probs = (err <= 0.25 * x.semi_amplitude_primary.to_numpy()[:, None]).mean(
            axis=1
        )
        p = np.array([1.0])
        for pr in probs:
            p = np.convolve(p, [1 - pr, pr])
        print(
            "phase test",
            label,
            len(x),
            "hits",
            score,
            "null expected",
            float(probs.sum()),
            "tail",
            float(p[score:].sum()),
        )

    import lamost_check

    print("LAMOST DR11 supplemental sample")
    lamost_check.verify(d, pd.read_csv(BASE / "lamost11.csv"))


if __name__ == "__main__":
    main()
