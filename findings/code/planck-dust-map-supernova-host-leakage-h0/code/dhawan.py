"""Does host leakage account for the -0.39 km/s/Mpc shift that Dhawan et al. (arXiv:2612.05932) find with a Planck dust map?

Their light-curve fits are not public here, so the mean effect is computed for their calibrator list with equal weight per
supernova, and for a Hubble-flow proxy drawn from Pantheon+ with their surveys and redshift ceilings.
Usage: dhawan.py <rehearse|unblind> <map>. Every map is compared with SFD, as in that paper.
"""
import json
import sys

import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord

from analysis import displaced, measure
from hosts import DATA, nearest, pantheon, rc3
from maps import ROOT, require_frozen

# K for their SALT2 coefficients (alpha 0.158, beta 2.834) and no i band, from the BVR rows of results/response.json.
ROWS = [r for r in json.loads((ROOT / "results/response.json").read_text())["rows"] if r["bands"] == "BVR"]
K = float(np.mean([-(r["dmB"] + 0.158 * r["dx1"] - 2.834 * r["dc"]) for r in ROWS]))
TO_H0 = -K * 68.65 * np.log(10) / 5  # km/s/Mpc per mag of leakage at the calibrators, relative to the Hubble flow
IN_PANTHEON = ["1981B", "1990N", "1994ae", "1995al", "1998aq", "2001el", "2002fk", "2005df", "2007af", "2011by", "2011fe",
               "2012cg", "2012fr", "2013aa", "2013dy", "2015F", "2017cbv", "2021pit"]


def sample_positions():
    p = pantheon().drop_duplicates("CID").set_index("CID")
    c = p.loc[IN_PANTHEON, ["RA", "DEC"]].rename(columns={"RA": "ra", "DEC": "dec"}).rename_axis("CID").reset_index()
    c = pd.concat([c, pd.read_csv(DATA / "pantheon/dhawan_extra.csv")[["CID", "ra", "dec"]]], ignore_index=True)
    r = rc3()
    r = r[r.r25 > 0.5].reset_index(drop=True)
    i, s = nearest(c, r, 10.0)
    assert (i >= 0).all(), "calibrator without an RC3 host"
    c = c.assign(host=[f"rc3-{k}" for k in i], r25=r.r25.values[i], off=s, cal=True)
    old = p.IDSURVEY.isin([5, 63, 64, 65, 66]) & (p.zHD < 0.03)  # CSP and CfA
    q = p[(p.IS_CALIBRATOR == 0) & (p.zHD > 0.01) & (old | ((p.IDSURVEY == 150) & (p.zHD < 0.06)))]  # 150 = Foundation
    q = q.rename(columns={"RA": "ra", "DEC": "dec"}).reset_index()[["CID", "ra", "dec"]].assign(r25=0.5, off=0.0, cal=False)
    q = q[~q.CID.isin(c.CID)].assign(host=lambda x: x.CID)
    t = pd.concat([c, q], ignore_index=True)
    g = SkyCoord(t.ra.values, t.dec.values, unit="deg").galactic
    return t.assign(l=g.l.deg, b=g.b.deg)


if __name__ == "__main__":
    mode, name = sys.argv[1:]
    t = sample_positions()
    cal, l0, b0 = t.cal.values, t.l.values, t.b.values
    nl, nb = displaced(t, seed=20261225)
    if mode == "unblind":
        require_frozen()
    else:
        l, b = displaced(t, seed=8)
        l0, b0 = l[:, 0], b[:, 0]
    (d, dn, f), (d0, dn0, f0) = (measure(m, t, l0, b0, nl, nb) for m in (name, "sfd"))
    ok = f0 + d0 < 0.25  # their Milky Way cut
    shift = lambda x: TO_H0 * (x[ok & cal].mean(0) - x[ok & ~cal].mean(0))
    host, null, fg = shift(d - d0), shift(dn - dn0), shift(f - f0)
    rng = np.random.default_rng(4)
    pick = lambda m: (d - d0)[rng.choice(np.where(ok & m)[0], (4000, (ok & m).sum()))].mean(1)
    out = dict(map=name, K=K, n_cal=int((ok & cal).sum()), n_hf=int((ok & ~cal).sum()), host_part=host, null_sd=null.std(),
               p=(1 + (null <= host).sum()) / (1 + len(null)), sampling_sd=(TO_H0 * (pick(cal) - pick(~cal))).std(),
               foreground_part=fg, total=host + fg, published=-0.39)
    out = {k: (v if isinstance(v, (str, int)) else float(v)) for k, v in out.items()}
    print(json.dumps(out))
    if mode == "unblind":
        (ROOT / f"results/dhawan_{name}.json").write_text(json.dumps(out, indent=1))
        t.assign(leak=d, leak_sfd=d0, foreground=f, foreground_sfd=f0).to_csv(ROOT / f"results/dhawan_{name}.csv", index=False, float_format="%.6g")
