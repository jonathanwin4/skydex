"""TIC 467261978. Independent checks on ZTF DR24 photometry and positions.

Python 3.10+ with NumPy. Run with no arguments for the included differential
series. To rebuild it, supply a CSV downloaded from URL as the first argument.
Pass a new directory as the second argument to keep the regenerated tables.
No network access. All times given here are HJD UTC minus 2,400,000.5.
"""
import csv
from pathlib import Path
from statistics import median
import sys
import numpy as np

URL = ("https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves"
       "?POS=CIRCLE+307.797533+60.596404+0.0028&FORMAT=csv")
STARS = {"r": (829208400014259, 829208400014231),
         "g": (829108400008578, 829108400008570)}
ZERO, SPACING = 59000.19413089, 0.4199259637661
HERE = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with path.open("w", encoding="utf8", newline="") as stream:
        w = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def derive(path):
    raw = read(path)
    rows = []
    theta = np.radians(98.15459)
    for band, (oid, ref) in STARS.items():
        def clean(r):
            return (int(r["catflags"]) == 0 and 0 < float(r["magerr"]) < .2
                    and float(r["hjd"]) - 2400000.5 < 60952)
        series = [r for r in raw if int(r["oid"]) == oid]
        base = median(float(r["mag"]) for r in series if float(r["hjd"])-2400000.5 < 60952)
        refs = {r["expid"]: r for r in raw if int(r["oid"]) == ref and clean(r)}
        refbase = median(float(r["mag"]) for r in refs.values())
        for a in series:
            dm = float(a["mag"])-base
            if not clean(a) or abs(dm) >= .55:
                continue
            b = refs.get(a["expid"])
            along = cross = rm = ""
            if b:
                east = (float(a["ra"])-float(b["ra"]))*3600000*np.cos(np.radians(60.5964))
                north = (float(a["dec"])-float(b["dec"]))*3600000
                along = round(east*np.sin(theta)+north*np.cos(theta), 5)
                cross = round(-east*np.cos(theta)+north*np.sin(theta), 5)
                rm = round(float(b["mag"])-refbase, 8)
            rows.append(dict(band=band, hmjd=round(float(a["hjd"])-2400000.5,9),
                             night=int(float(a["mjd"])+.5), dm=round(dm,8),
                             air=float(a["airmass"]), ref_dm=rm, along=along, cross=cross))
    return rows


def event_pairs(x, t, mag, maxdays=10000):
    cycle = np.rint(x).astype(int)
    ph = x-cycle
    best = {}
    for i in np.argsort(abs(ph),kind="stable"):
        if abs(ph[i]) < .035:
            best.setdefault(cycle[i], i)
    opts = sorted((abs(ph[i]-ph[j])*SPACING*1440, i, j)
                  for u,i in best.items() for v,j in best.items()
                  if u%2==0 and v%2==1 and abs(int(t[i])-int(t[j]))<=maxdays)
    used, out = set(), []
    for dt,i,j in opts:
        if dt <= 5 and i not in used and j not in used:
            used.update((i,j))
            out.append(mag[j]-mag[i])
    return np.array(out)


def position_pairs(phase, true_phase, t, night, air, along, cross, shifted):
    # Each night can appear once, as either a baseline or a dip.
    ok = np.isfinite(along)
    if shifted:
        ok &= true_phase >= .12
    core = {}
    for i in np.argsort(phase,kind='stable'):
        if ok[i] and phase[i] < .035:
            core.setdefault(night[i],i)
    side = np.where(ok & (phase>=.15) & (phase<=.40))[0]
    opts = sorted((((air[i]-air[j])/.05)**2+((t[i]-t[j])/50)**2,i,j)
                  for i in core.values() for j in side
                  if night[i]!=night[j] and abs(t[i]-t[j])<100)
    used, out = set(), []
    for _,i,j in opts:
        if night[i] in used or night[j] in used:
            continue
        used.update((night[i],night[j]))
        out.append((along[i]-along[j],cross[i]-cross[j]))
    return np.array(out).T


def residual(f, t, y, order=5):
    phase = 2*np.pi*f*(t[:,None]-59000)*np.arange(1,order+1)
    design = np.column_stack((np.ones(len(t)),np.cos(phase),np.sin(phase)))
    return np.mean((y-design @ np.linalg.lstsq(design,y,rcond=None)[0])**2)**.5


def check(rows):
    folded, checks = [], []
    for band in STARS:
        sub = [r for r in rows if r['band']==band]
        def col(name):
            return np.array([float(r[name]) if r[name]!='' else np.nan for r in sub])
        t, m, n, a, l, c, ref = map(col, ('hmjd','dm','night','air','along','cross','ref_dm'))
        x = (t-ZERO)/SPACING
        true = abs(x-np.rint(x))
        # Local frequency check, not a blind search or a false-alarm test.
        candidates = 1/SPACING + np.linspace(-.00005,.00005,201)
        fit = candidates[np.argmin([residual(f,t,m) for f in candidates])]
        rms = residual(fit,t,m)
        aliases = [residual(fit+h,t,m) for h in (-2,-1,-1.002738,1,1.002738,2)]
        print(band,len(t),"local spacing, rms and best daily-alias rms",1/fit,rms,min(aliases))
        phase2 = (x+.5)%2-.5
        for k in range(100):
            lo = -.5+.02*k
            keep = (phase2>=lo)&(phase2<lo+.02)
            if keep.any():
                folded.append(dict(band=band,phase=round(lo+.01,3),n=sum(keep),
                                   dm=round(float(np.median(m[keep])),6)))
        for offset in (0,.25,-.25):
            u = x-offset
            q = abs(u-np.rint(u))
            def depth(y):
                return np.nanmedian(y[q<.035])-np.nanmedian(y[(q>.15)&(q<.40)])
            d = event_pairs(u,t,m)
            near = event_pairs(u,t,m,120)
            along, across = position_pairs(q,true,t,n,a,l,c,offset!=0)
            row = dict(band=band,offset=offset,depth=round(depth(m),6),
                       refdepth=round(depth(ref),6),odd_fainter=sum(d>0),pairs=len(d),
                       odd_minus_even=round(np.median(d),6),near_odd=sum(near>0),
                       near=len(near),toward_bright=sum(along<0),matches=len(along),
                       shift_mas=round(np.median(along),3),cross_mas=round(np.median(across),3))
            checks.append(row)
            print(*row.values())
    return folded,checks


if __name__ == '__main__':
    data = derive(Path(sys.argv[1])) if len(sys.argv)>1 else read(HERE/'ztf_relative.csv')
    fold, tests = check(data)
    if len(sys.argv)>2:
        out = Path(sys.argv[2])
        out.mkdir(parents=True,exist_ok=False)
        write(out/'ztf_relative.csv',data)
        write(out/'ztf_fold.csv',fold)
        write(out/'ztf_tests.csv',tests)
