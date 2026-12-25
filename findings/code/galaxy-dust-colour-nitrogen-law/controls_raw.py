"""Controls that need the raw downloads. Usage: python3 controls_raw.py RAW_DIR      (writes controls_raw.json)

1 emission lines taken out of the imaging bands      2 colour from the spectrum instead of imaging
3 other signal-to-noise cuts and BPT classes          4 galaxies observed by both SDSS and DESI"""

import json
import sys

import numpy as np
import pandas as pd
from dustlaw import FROZEN, MODELS, err, fit, law, rms
from select_galaxies import HERE, SDSS_BANDS, colour, desi, matches, sdss

raw = sys.argv[1]
BANDS = {"fg": (3900, 5450), "fr": (5600, 7000), "fi": (6780, 8250), "fz": (8250, 10000)}
frozen = json.load(open(f"{HERE}/frozen_constants.json"))
out = {}


def score(p, t):
    return round(rms(t.d - law(p, t), err(t)), 4)


def without_lines(t, hbeta=None):
    """Imaging colour after removing the emission lines. Hbeta is Halpha/3.9 unless given, so the measured value never enters."""
    t = t.copy()
    a, b = t.cha, t.chb.clip(lower=1e-3)
    hb = t.ha / 3.9 if hbeta is None else hbeta
    o3 = t.o3.clip(lower=0)
    lines = {6563: t.ha / a, 6584: t.n2 / a, 6548: t.n2 / 3 / a, 6717: t.s17 / a, 6731: t.s31 / a, 5007: o3 / b, 4959: o3 / 3 / b, 4861: hb / b}
    for band, (lo, hi) in BANDS.items():
        light = sum(np.where((w * (1 + t.z) > lo) & (w * (1 + t.z) < hi), e * (1 + t.z), 0) for w, e in lines.items())
        t[band] += 2.5 * np.log10(1 + light / (hi - lo))
    t["c"] = colour(-0.4 * t[["fu", "fg", "fr", "fi", "fz"]].values, SDSS_BANDS, t.z)
    return t[t.c.between(-0.5, 0.35)]


t = sdss(raw)
t = t[t.z < 0.2]
train, test = t[t.plate % 4 == 0], t[t.plate % 4 != 0]
out["unseen SDSS, z < 0.2"] = {"galaxies": len(test), "rms": score(FROZEN, test)}
a, b = without_lines(train), without_lines(test)
p = fit(law, FROZEN, a)
out["emission lines removed from the bands"] = {"constants": p.round(3).tolist(), "rms": score(p, b)}
out["measured instead of expected Hbeta: change of colour"] = round(float((without_lines(test, test.hb).c - b.c).std()), 5)
rng = np.random.default_rng(5)
fake = test.assign(d=rng.permutation(test.d.to_numpy()))  # no link between dust and colour ...
moved = without_lines(fake.assign(hb=fake.ha / 10**fake.d), fake.ha / 10**fake.d).c - without_lines(fake).c
fake = fake.loc[moved.index].assign(c=lambda x: x.c - moved)  # ... except that the fake Hbeta sits in the g band
out["slope of log Halpha/Hbeta with colour"] = {
    "real": round(float(np.polyfit(test.c, test.d, 1)[0]), 3),
    "mock without a link, Hbeta light left in the band": round(float(np.polyfit(fake.c, fake.d, 1)[0]), 4),
}
a, b = (s.assign(c=np.log10(s.cha / s.chb.clip(lower=1e-3))) for s in (train, test))
a, b = a[a.c.between(-0.5, 0.35)], b[b.c.between(-0.5, 0.35)]
p = fit(law, FROZEN, a)
out["colour from the spectrum"] = {"constants": p.round(3).tolist(), "rms": score(p, b)}
RIVALS = ["Stasinska & Sodre 2001 (two equivalent widths)", "Colour only", "Maheson+ 2024, weights free", "Garn & Best 2010 (mass)"]
for name, s in {
    "Halpha S/N > 15": sdss(raw, sn=15),
    "Halpha S/N > 60": sdss(raw, sn=60),
    "star-forming by the BPT diagram": test.query("bpt == 1"),
    "composite or active nucleus by the BPT diagram": test.query("bpt >= 3"),
}.items():
    s = s[(s.z < 0.2) & (s.plate % 4 != 0)]
    best = min((rms(s.d - MODELS[n][0](frozen[n], s), err(s)), n) for n in RIVALS)
    out[name] = {"galaxies": len(s), "rms": score(FROZEN, s), "median": round(float((s.d - law(FROZEN, s)).median()), 4)}
    out[name] |= {"best published": best[1], "its rms": round(best[0], 4)}

d = desi(raw, range(12), 0.2)
m = matches(raw).drop_duplicates("tid")[["tid", "plate", "mjd", "fib"]]
b = test.merge(d.merge(m[m.plate % 4 != 0], on="tid"), on=["plate", "mjd", "fib"], suffixes=("", "_desi"))
use = lambda *cols: b.assign(**{c: b[c + "_desi"] for c in cols})
free = lambda s: fit(lambda p, s: law(p[:4], s) + p[4], FROZEN + [0.0], s).round(3).tolist()
out["galaxies in both surveys"] = {
    "galaxies": len(b),
    "DESI minus SDSS, log Halpha/Hbeta: median": round(float((b.d_desi - b.d).median()), 4),
    "scatter": round(float(1.4826 * (b.d_desi - b.d - (b.d_desi - b.d).median()).abs().median()), 4),
    "law refitted (k, c0, nitrogen, softness, offset)": {
        "all from SDSS": free(b),
        "DESI colour": free(use("c")),
        "DESI [N II] width": free(use("w_n2")),
        "DESI Halpha/Hbeta": free(use("d", "e")),
        "all from DESI": free(use("c", "w_n2", "d", "e")),
    },
}
print(json.dumps(out, indent=1))
json.dump(out, open(f"{HERE}/controls_raw.json", "w"), indent=1)
