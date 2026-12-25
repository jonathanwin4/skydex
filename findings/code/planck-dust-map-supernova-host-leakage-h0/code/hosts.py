"""Calibrator hosts, optical sizes and catalogued far-infrared fluxes. No reddening map is read here."""
from pathlib import Path

import numpy as np
import pandas as pd
from astropy import units as u
from astropy.coordinates import SkyCoord

DATA = Path(__file__).resolve().parents[1] / "data"
HOST = {  # Riess et al. 2022, Table 6
    "1981B": "NGC 4536", "1990N": "NGC 4639", "1994ae": "NGC 3370", "1995al": "NGC 3021", "1997bp": "NGC 4680",
    "1997bq": "NGC 3147", "1998aq": "NGC 3982", "1998dh": "NGC 7541", "1999cp": "NGC 5468", "1999dq": "NGC 976",
    "2001bg": "NGC 2608", "2001el": "NGC 1448", "2002cr": "NGC 5468", "2002dp": "NGC 7678", "2002fk": "NGC 1309",
    "2003du": "UGC 9391", "2005W": "NGC 691", "2005cf": "NGC 5917", "2005df": "NGC 1559", "2005df_ANU": "NGC 1559",
    "2006D": "MCG -1-33- 34", "2006bh": "NGC 7329", "2007A": "NGC 105", "2007af": "NGC 5584", "2007sr": "NGC 4038",
    "2008fv_comb": "NGC 3147", "2009Y": "NGC 5728", "2009ig": "NGC 1015", "2011by": "NGC 3972", "2011fe": "NGC 5457",
    "2012cg": "NGC 4424", "2012fr": "NGC 1365", "2012ht": "NGC 3447", "2013aa": "NGC 5643", "2013dy": "NGC 7250",
    "2015F": "NGC 2442", "2017cbv": "NGC 5643", "2017erp": "NGC 5861", "2018gv": "NGC 2525", "2019np": "NGC 3254",
    "2021hpr": "NGC 3147", "2021pit": "NGC 1448", "ASASSN-15so": "NGC 3583",
}


def tsv(name):
    lines = [x for x in (DATA / "iras" / name).read_text(errors="replace").splitlines() if x and x[0] != "#"]
    head = lines[0].split("\t")
    d = pd.DataFrame([x.split("\t") for x in lines[3:]], columns=head).apply(lambda s: s.str.strip())
    return d


def pantheon():
    d = pd.read_csv(DATA / "pantheon/PantheonSH0ES.dat", sep=r"\s+", dtype={"CID": str})
    g = SkyCoord(d.RA.values, d.DEC.values, unit="deg").galactic
    return d.assign(l=g.l.deg, b=g.b.deg)


def rbgs():
    d = tsv("rbgs.tsv")
    for c in ("_RAJ2000", "_DEJ2000", "F60um", "F100um"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    return d.rename(columns={"_RAJ2000": "ra", "_DEJ2000": "dec", "F60um": "f60", "F100um": "f100"}).dropna(subset=["f100"])


def rc3():
    d = tsv("rc3.tsv")
    for c in ("_RAJ2000", "_DEJ2000", "D25", "R25"):
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d["r25"] = 0.5 * 0.1 * 10 ** d.D25  # semi-major axis, arcmin
    return d.rename(columns={"_RAJ2000": "ra", "_DEJ2000": "dec"}).dropna(subset=["ra", "dec"]).reset_index(drop=True)


def nearest(a, b, radius):
    """Index in b of the nearest neighbour of each a, or -1 beyond radius (arcmin)."""
    i, s, _ = SkyCoord(a.ra.values, a.dec.values, unit="deg").match_to_catalog_sky(SkyCoord(b.ra.values, b.dec.values, unit="deg"))
    return np.where(s < radius * u.arcmin, i, -1), s.arcmin


if __name__ == "__main__":
    p, r, bright = pantheon(), rc3(), rbgs()
    jy = pd.read_csv(DATA / "iras/jy12.csv")
    # Units of the 1.2 Jy survey columns are checked against RBGS rather than assumed.
    i, s = nearest(bright, jy, 1.0)
    m = i >= 0
    ratio = np.log10(bright.f60.values[m]) - jy.nf60.values[i[m]] / 1000
    print("RBGS x 1.2Jy:", m.sum(), "log10(F60) - nf60/1000: median %.3f, 16-84%% %.3f %.3f" % (np.median(ratio), *np.percentile(ratio, [16, 84])))
    cal = p[p.IS_CALIBRATOR == 1].drop_duplicates("CID")
    pos = pd.DataFrame(dict(ra=cal.RA.values, dec=cal.DEC.values))
    r["label"] = np.where(r["name"].str.len() > 0, r["name"], r["altname"])
    for cid, ra, dec in zip(cal.CID, cal.RA, cal.DEC):
        d = SkyCoord(ra, dec, unit="deg").separation(SkyCoord(r.ra.values, r.dec.values, unit="deg")).arcmin
        near = np.argsort(d)[:3]
        print(f"{cid:12s} {HOST[cid]:14s} | " + " ; ".join(f"{r.label[k]}/{r.altname[k]} {d[k]:.2f}' r25={r.r25[k]:.2f}" for k in near))
