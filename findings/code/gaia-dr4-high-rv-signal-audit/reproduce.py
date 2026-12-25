"""Reproduce the Gaia DR4 velocity comparison from the supplied cross-match tables."""

import json
from pathlib import Path
from math import sqrt
import pandas as pd, numpy as np
from scipy.stats import fisher_exact
from astropy.coordinates import SkyCoord, Galactocentric
from astropy import units as u

HERE = Path(__file__).resolve().parent


def read():
    a = pd.concat(
        [
            pd.read_csv(
                HERE / f"comparisons_{k}.csv", dtype={"source_id": str, "ob": str}
            )
            for k in [0, 1, 2]
        ],
        ignore_index=True,
    )
    totals = json.loads((HERE / "counts.json").read_text())
    print("Gaia targets", totals.pop("gaia"), "usable ground rows", sum(totals.values()))
    lines = pd.read_csv(HERE / "lines.csv", dtype={"obsid": str})
    spectra = a[(a.survey == "lamost") & (a["shift"] == 0)].merge(
        lines, left_on="ob", right_on="obsid", validate="one_to_many"
    )
    assert len(spectra) == len(lines) == 27
    print("Balmer line checks (km/s)")
    print(
        spectra.groupby("source_id").agg(
            Gaia=("rv", "first"), observations=("ob", "nunique"),
            days=("mjd_y", "nunique"), lines=("line", "size"),
            vmin=("center_kms", "min"), vmax=("center_kms", "max"),
        ).to_string()
    )
    a["gap"] = abs(a.v - a.rv)
    a["discrepant"] = a.gap > 100
    a["agree"] = a.gap <= np.maximum(20, 3 * np.hypot(a.erv, a.e))
    a["clean"] = (
        (a.ruwe < 1.4)
        & (a.bad == False)
        & (a.blended == 0)
        & (a.nrv >= 10)
        & (a.erv < 30)
    )
    print(
        "Source counts by split before deduplication",
        a.groupby(["hold", "survey", "shift"]).source_id.nunique().to_dict(),
    )
    print(
        "Total true and shifted positions",
        a.groupby("shift").source_id.nunique().to_dict(),
    )
    # Ground error selects among multiple matches. Discovery stars cannot enter the holdout.
    m = a[a["shift"] == 0].copy()
    b = m.sort_values(["hold", "e", "ob"]).drop_duplicates("source_id").copy()
    print(
        "Counts after deduplication",
        b.groupby(["hold", "survey"]).source_id.count().to_dict(),
    )
    r = m.groupby("source_id").agg(
        vlo=("v", "min"),
        vhi=("v", "max"),
        days=("mjd", "nunique"),
        surveys=("survey", "nunique"),
    )
    b = b.join(r, on="source_id")
    b["stable"] = (
        (b.days > 1) | (b.surveys > 1) | ((b.Nvis >= 2) & (b.s_HRV < 10))
    ) & ((b.vhi - b.vlo) < 20)
    return b


def rate(b):
    k = int(b.discrepant.sum())
    n = len(b)
    if not n:
        return [0, 0, None, None]
    # Marginal Wilson bounds describe counting precision only.
    z = 1.96
    p = k / n
    d = 1 + z * z / n
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    center = (p + z * z / (2 * n)) / d
    return [n, k, round(center - h, 4), round(center + h, 4)]


def stats(b):
    sel = b[b.score <= 0.05]
    print(
        "Agreements by survey",
        b.groupby("survey").agg(
            agree=("agree", "sum"), bad=("discrepant", "sum"), total=("v", "size")
        ),
    )
    print("All heliocentric fast, discrepant", rate(b))
    print("Low score", rate(sel))
    for key, z in [
        ("discovery", sel[sel.hold == 0]),
        ("held-out", sel[sel.hold == 1]),
        ("extension", sel[sel.hold == 2]),
        ("pooled", sel),
        ("tight", sel[sel.same_ID & sel.clean & (sel.sep < 0.5)]),
        ("repeats", sel[sel.stable]),
        ("lamost", sel[sel.survey == "lamost"]),
        ("high-RV", sel[sel.rv.abs() > 500]),
        ("400–500", sel[sel.rv.abs() <= 500]),
    ]:
        l = rate(z[z.sn <= 3])
        h = rate(z[z.sn > 3])
        print(
            key,
            l,
            h,
            "two-sided Fisher",
            fisher_exact([[l[1], l[0] - l[1]], [h[1], h[0] - h[1]]]).pvalue,
        )
    for k in (3, 5, 10):
        for w in (sel, b):
            print(
                "S/N >",
                k,
                "among",
                len(w),
                "low",
                rate(w[w.sn <= k]),
                "high",
                rate(w[w.sn > k]),
            )
    print(
        "Tight velocities sample",
        sel[sel.stable & sel.discrepant][
            ["source_id", "v", "rv", "vlo", "vhi", "sn", "score", "sep", "hold"]
        ]
        .head(12)
        .to_string(index=False),
    )


def motion(b):
    # Sensitivity diagnostic. The distance perturbation is not a posterior or an escape model.
    b = b.copy()
    b["plx"] = b.parallax - b.bias.fillna(0)
    z = b[
        (b.plx > 5 * b.ep) & b.clean & b.agree & b.pmra.notna() & b.pmdec.notna()
    ].copy()
    for k in (0, 2):
        c = SkyCoord(
            z.ra.to_numpy() * u.deg,
            z.dec.to_numpy() * u.deg,
            distance=1 / (z.plx + k * (1.2 * z.ep + 0.03)).to_numpy() * u.kpc,
            pm_ra_cosdec=z.pmra.to_numpy() * u.mas / u.yr,
            pm_dec=z.pmdec.to_numpy() * u.mas / u.yr,
            radial_velocity=z.v.to_numpy() * u.km / u.s,
        )
        z["speed" + str(k)] = c.transform_to(Galactocentric()).velocity.norm().value
    print("Motion diagnostic n:", len(z), "maxima", z.speed0.max(), z.speed2.max())
    print(
        z.nlargest(4, "speed2")[
            ["source_id", "rv", "v", "speed0", "speed2", "score"]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    b = read()
    stats(b)
    motion(b)
