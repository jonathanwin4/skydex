"""Positive controls: known benchmarks, and synthetic hosts injected at blank control positions."""
import json
import sys

import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord

import maps
from analysis import displaced, targets
from hosts import rbgs, rc3
from maps import ROOT, excess, source_removed
from training import FWHM, profile, ring_start

name = sys.argv[1]
r, f = rc3(), rbgs().set_index("Name")
out = {"map": name, "benchmarks": {}}
for g in ("NGC 224", "NGC 598", "NGC 253", "NGC 5194", "NGC 4631", "NGC 6946"):
    k = r.index[r["name"].str.replace(r"\s+", " ", regex=True) == g][0]
    c = SkyCoord(r.ra[k], r.dec[k], unit="deg").galactic
    d, fg = excess(name, c.l.deg, c.b.deg, ring_start(r.r25[k], 0.0))
    out["benchmarks"][g] = dict(excess=float(d), foreground=float(fg), sfd_removed=bool(source_removed(np.array([c.l.deg]), np.array([c.b.deg]))[0]))

# Injection: a synthetic host with the flux, size and offset of each calibrator is added to the map at a blank position.
t = targets()
t = t[t.cal].drop_duplicates("host").reset_index(drop=True)
nl, nb = displaced(t, seed=99)
r1 = ring_start(t.r25.values, t.off.values)
AMP, SCALE = 8.0e-9, 0.22
truth_map = maps.sample
rec = []
for j in range(40):
    l0, b0 = nl[:, j], nb[:, j]
    pa = np.random.default_rng(j).uniform(0, 360, len(t))
    centre = SkyCoord(l0, b0, unit="deg", frame="galactic").directional_offset_by(pa * u.deg, t.off.values * u.arcmin)

    def injected(n, l, b):
        wide = lambda x: np.reshape(x, np.shape(x) + (1,) * (np.ndim(l) - 1))
        s = SkyCoord(l, b, unit="deg", frame="galactic").separation(centre.reshape(centre.shape + (1,) * (np.ndim(l) - 1))).arcmin
        return truth_map(n, l, b) + AMP * wide(t.f100.values) * profile(s, wide(t.r25.values), SCALE, FWHM[n])

    blank, _ = excess(name, l0, b0, r1)
    maps.sample = injected
    got, _ = excess(name, l0, b0, r1)
    maps.sample = truth_map
    rec.append(got - blank)
truth = AMP * t.f100.values * profile(t.off.values, t.r25.values, SCALE, FWHM[name])
rec = np.array(rec)
out["injection"] = dict(true_mean=float(truth.mean()), recovered_mean=float(rec.mean()), ratio=float(rec.mean() / truth.mean()),
                        worst_host_ratio=float((rec.mean(0) / np.maximum(truth, 1e-9))[truth > 1e-3].min()))
(ROOT / f"results/controls_{name}.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
