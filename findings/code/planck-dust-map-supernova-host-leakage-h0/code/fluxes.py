"""Catalogued 100 micron flux of every calibrator host: RBGS, then the IRAS 1.2 Jy survey, then FSC, then PSC."""
import io
import subprocess

import numpy as np
import pandas as pd

from hosts import DATA, HOST, nearest, rbgs, rc3

r = rc3()
label = (r["name"] + "|" + r.altname).str.replace(r"\s+", " ", regex=True)


def find(name):
    k = name.replace("NGC ", "NGC ").upper()
    pat = {"UGC 9391": "UGC 9391", "MCG -1-33- 34": "MCG -1-33- 34"}.get(name, k)
    hit = [i for i, s in enumerate(label) if pat in [x.strip() for x in s.split("|")]]
    assert len(hit) == 1, (name, hit)
    return hit[0]


def irsa(table, ra, dec):
    q = (f"SELECT fnu_60, fnu_100, fqual_60, fqual_100 FROM {table} WHERE CONTAINS(POINT('ICRS',ra,dec),"
         f"CIRCLE('ICRS',{ra:.5f},{dec:.5f},{1.5/60:.5f}))=1")
    out = subprocess.run(["curl", "-sfG", "--max-time", "40", "https://irsa.ipac.caltech.edu/TAP/sync", "--data-urlencode", "QUERY=" + q,
                          "--data-urlencode", "FORMAT=csv"], check=True, capture_output=True, text=True).stdout
    assert out.startswith("fnu_60"), out[:200]  # an error page is not an empty match
    return pd.read_csv(io.StringIO(out))


h = pd.DataFrame(dict(host=sorted(set(HOST.values()))))
k = [find(x) for x in h.host]
h = h.assign(ra=r.ra.values[k], dec=r.dec.values[k], r25=r.r25.values[k], f60=np.nan, f100=np.nan, source="none")
bright, jy = rbgs(), pd.read_csv(DATA / "iras/jy12.csv")
jy = jy.assign(f60=10 ** (jy.nf60 / 1000 - 1), f100=10 ** (jy.nf100 / 1000 - 1))
for cat, name in ((bright, "RBGS"), (jy, "IRAS 1.2 Jy")):
    i, _ = nearest(h, cat, 2.0)
    use = (i >= 0) & (h.source == "none").values
    h.loc[use, ["f60", "f100"]] = cat[["f60", "f100"]].values[i[use]]
    h.loc[use, "source"] = name
for j in h.index[h.source == "none"]:
    for table in ("irasfsc", "iraspsc"):
        q = irsa(table, h.ra[j], h.dec[j])
        if len(q):
            limit = " (F100 upper limit)" if q.fqual_100[0] == 1 else ""
            h.loc[j, ["f60", "f100", "source"]] = [q.fnu_60[0], q.fnu_100[0], table[4:].upper() + limit]
            break
h.to_csv(DATA.parent / "results/host_fluxes.csv", index=False, float_format="%.5g")
print(h.to_string())
