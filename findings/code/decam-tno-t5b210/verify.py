"""Independent standard-library refit from timed W84 and 568 astrometry and observer vectors.

Run with python3 -I -B verify.py. Angles are in degrees, lengths in AU and
time in days. Ephemeris vectors in the CSV are inputs, as are the measured
photometry and off-night aperture ratios. No external catalogue is queried.
"""
import csv
import datetime as dt
import json
import hashlib
import math as m
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "astrometry.csv").open() as stream:
    rows = list(csv.DictReader(stream))
with (root / "astrometry_568.csv").open() as stream:
    cfht = list(csv.DictReader(stream))
report = json.loads((root / "orbit.json").read_text())
mu = .01720209895**2 * 1.00134
c = 173.1446326846693
arc = 648000 / m.pi
epoch = report["epoch_mjd_tdb"]
T = lambda a: list(zip(*a))
def dot(a,b):
    return m.fsum(x*y for x,y in zip(a,b))
def cross(a,b):
    x,y,z = a
    i,j,k = b
    return [y*k-z*j,z*i-x*k,x*j-y*i]
def norm(a):
    return m.sqrt(dot(a,a))
def unit(a):
    return [v/norm(a) for v in a]
def mv(a,x):
    return [dot(row,x) for row in a]
def product(a,b):
    return [mv(T(b),row) for row in a]
def inv(a):
    n = len(a)
    b = [list(r)+[float(j==i) for j in range(n)] for i,r in enumerate(a)]
    for i in range(n):
        k = max(range(i,n),key=lambda j:abs(b[j][i]))
        b[k],b[i] = b[i],b[k]
        b[i] = [z/b[i][i] for z in b[i]]
        for j in range(n):
            if i!=j:
                b[j] = [z-b[j][i]*v for z,v in zip(b[j],b[i])]
    return [r[n:] for r in b]
def frame(state):
    p,v = state[:3],state[3:]
    r = norm(p)
    a = 1/(2/r-dot(v,v)/mu)
    h = cross(p,v)
    ev = [x/mu-y/r for x,y in zip(cross(v,h),p)]
    e,P,H = norm(ev),unit(ev),unit(h)
    E = m.atan2(dot(p,v)/m.sqrt(a*mu),1-r/a)
    return a,e,E-e*m.sin(E),P,cross(H,P),H
def elements(state):
    a,e,M,P,Q,H = frame(state)
    P,H = [mv(report["icrs_to_ecliptic"],v) for v in [P,H]]
    N = unit([-H[1],H[0],0])
    angles = [m.acos(H[2]),m.atan2(N[1],N[0]),m.atan2(dot(cross(N,P),H),dot(N,P)),M]
    return [a,e]+[m.degrees(x)%360 for x in angles]+[a*(1-e)]
def apparent(basis,t,R):
    a,e,M0,P,Q,_ = basis
    lt = 0
    for _ in range(3):
        M = M0 + m.sqrt(mu/a**3)*(t-epoch-lt)
        E = M
        for _ in range(6):
            E -= (E-e*m.sin(E)-M)/(1-e*m.cos(E))
        f,g = a*(m.cos(E)-e),a*m.sqrt(1-e*e)*m.sin(E)
        v = [f*p+g*q-r for p,q,r in zip(P,Q,R)]
        lt = norm(v)/c
    x,y,z = v
    return m.atan2(y,x)%(2*m.pi),m.atan2(z,m.hypot(x,y))
def errors(row):
    if row["stn"] == "W84":
        return (float(row["sig"]),)*2
    return float(row["sig_E_as"]), float(row["sig_N_as"])

def datum(row):
    return (float(row["mjd_tdb"]),[float(row[k]) for k in "XYZ"],
            m.radians(float(row["ra"])),m.radians(float(row["dec"])),errors(row))
def residuals(state,points,weighted=True):
    basis = frame(state)
    result = []
    for t,R,ra,dec,s in points:
        a,b = apparent(basis,t,R)
        east,north = s if weighted else (1,1)
        # Observed minus computed, in the tangent plane at the model position.
        result.extend([(ra-a)*m.cos(b)*arc/east,(dec-b)*arc/north])
    return result
def derivative(fn,state):
    cols = []
    for i,h in enumerate([1e-6]*3+[2e-10]*3):
        x,y = state[:],state[:]
        x[i]+=h
        y[i]-=h
        cols.append([(a-b)/(2*h) for a,b in zip(fn(x),fn(y))])
    return T(cols)
def refit(records):
    data = list(map(datum,records))
    fn = lambda x:residuals(x,data)
    # Deliberately rounded initial state. Solve in column-scaled coordinates.
    x = [-34.47,-20.58,-7.71,.00165,-.00210,-.00102]
    for _ in range(9):
        j = T(derivative(fn,x))
        scales = [norm(col) for col in j]
        j = [unit(col) for col in j]
        ci = inv(product(j,T(j)))
        step = mv(ci,mv(j,fn(x)))
        x = [z-d/s for z,d,s in zip(x,step,scales)]
        if norm(step)<1e-5:
            break
    cov = [[v/(a*b) for b,v in zip(scales,row)] for a,row in zip(scales,ci)]
    jac = derivative(elements,x)
    ce = product(product(jac,cov),T(jac))
    sig = [m.sqrt(row[i]) for i,row in enumerate(ce)]
    r = residuals(x,data,False)
    return x,cov,elements(x),sig,dot(fn(x),fn(x)),m.sqrt(dot(r,r)/len(r)),ce
def check(a,b,tol):
    if abs(a-b)>tol or not m.isfinite(a):
        raise ValueError((a,b,tol))

def check_ades(records, station, filename, digest):
    raw = (root / filename).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest, filename
    lines = [l for l in raw.decode().splitlines() if not l.startswith(("#","!"))]
    psv = [[x.strip() for x in l.split("|")] for l in lines]
    assert len(psv) == len(records)+1
    for row,values in zip(records,psv[1:]):
        p = dict(zip(psv[0],values))
        assert len(values)==16 and p["obsTime"]==row["obsTime"] and p["stn"]==row["stn"]==station
        assert p["mode"]=="CCD" and p["trkSub"]=="T5B210" and p["band"]==row["band"]
        assert p["astCat"]==p["photCat"]=="Gaia3" and p["notes"]=="Z"
        if station=="W84":
            assert p["remarks"]=="NOIRLab/DECam "+row["exposure"]+" ccd="+row["ccd"]
            assert float(row["p2_rho"])+3*float(row["p2_error"])<.5
        else:
            assert p["remarks"]==f'CFHT/MegaCam {row["image"]} ext={row["ext"]} {row["filter"].upper()}'
            assert int(row["gaia_stars"])>=3 and p["band"]=="Sr"
        ts = dt.datetime.fromisoformat(p["obsTime"].rstrip("Z"))
        check((ts-dt.datetime(1858,11,17)).total_seconds(),float(row["mjd"])*86400,.00051)
        for col,src,precision in [("ra","ra",7),("dec","dec",7),("mag","mag",3),("rmsMag","magerr",3)]:
            check(float(p[col]),float(row[src]),.501*10**-precision)
        for col,s in zip(("rmsRA","rmsDec"), errors(row)):
            check(float(p[col]),s,.0000501)
        check(float(p["logSNR"]),m.log10(float(row["snr"])),.000501)
    print(filename, station, len(records), "rows agree at submitted precision, SHA-256 matches")

def nights(records):
    return sorted({r["obsTime"][:10] for r in records})

def solution(title,records,expected,places):
    x,C,el,sigma,chi,rms,ce = refit(records)
    dof = 2*len(records)-6
    radial = rms*m.sqrt(2)
    check(chi,expected["chi2"],1e-5)
    check(rms,expected["rms_coord"],1e-6)
    check(radial,expected["rms_radial"],1e-6)
    assert dof==expected["dof"]
    print(f"{title}, {len(records)} positions on {len(nights(records))} nights")
    print(f"chi2 = {chi:.2f} ({chi:.6f}), dof = {dof}, RMS coordinate {rms:.6f} and radial {radial:.6f} arcsec")
    for matrix,target in [(C,expected["cov_state"]),(ce,expected["cov_elements"])]:
        for i,row in enumerate(matrix):
            for k,v in enumerate(row):
                check(v,target[i][k],.0005*m.sqrt(target[i][i]*target[k][k]))
    for i,(label,n) in enumerate(zip(["a (AU)","e","i (deg)","node (deg)","peri (deg)","M (deg)","q (AU)"],places)):
        check(el[i],expected["elements"][i],2e-5)
        check(sigma[i],expected["sigma"][i],sigma[i]*.0004)
        for measured,key in [(el[i],"elements"),(sigma[i],"sigma")]:
            assert round(measured,n)==round(expected[key][i],n), (label,measured,expected[key][i])
        print(f"  {label:11} {el[i]:.{n}f} ± {sigma[i]:.{n}f}")
    return x,C,el,sigma,chi,rms

check_ades(rows,"W84","astrometry.psv","f9f06b89c8c08f31578a88d6c96013f6394fe7d8f40924eefdc0f1e6da1b6b1b")
check_ades(cfht,"568","T5B210_568.psv","f7f124f2a0c65a961dbb8d0c59c5d28c7714b04718726f7bb53d7c8ba153e04c")
assert len({r["measid"] for r in rows})==len(rows)==report["n_W84"]==27
assert len({r["image"] for r in cfht})==len(cfht)==report["n_568"]==4
assert nights(cfht)==["2014-05-22","2014-05-28","2015-04-19"]
both = sorted(rows+cfht,key=lambda r:float(r["mjd"]))
assert len(nights(rows))==7 and len(nights(both))==10
span = float(both[-1]["mjd"])-float(both[0]["mjd"])
check(span,report["span"],1e-8)
assert report["mu"]==mu and report["c_au_day"]==c
print(f"J2000 ecliptic, epoch MJD {epoch:.9f} TDB, span {span:,.2f} days")
w,Cw,*_ = solution("DECam alone",rows,report["reference"],[3,4,4,4,3,3,3])
unflagged = [r for r in rows if int(r["dq"])==0]
u = refit(unflagged)
print("W84 excluding",len(rows)-len(unflagged),"flagged positions, a = %.3f ± %.3f AU"%(u[2][0],u[3][0]))
p = report["reference"]["prediction"]
ra,dec = apparent(frame(w),p["tdb"],p["R"])
j = derivative(lambda s:residuals(s,[(p["tdb"],p["R"],ra,dec,(1,1))]),w)
(a,b),(_,d) = product(product(j,Cw),T(j))
axes = [m.sqrt((a+d+sign*m.hypot(a-d,2*b))/2) for sign in [1,-1]]
for actual,expected in zip(axes,p["sigma_axes_as"]):
    check(actual,expected,.003)
print(p["utc"],"W84-only prediction sigma axes (arcsec)",axes)

# Test the second instrument against a fit that has never used its positions.
forecasts = []
for r in cfht:
    t,R,ra,dec,_ = datum(r)
    forecast = apparent(frame(w),t,R)
    for val,key in zip(forecast,["pred_ra_deg","pred_dec_deg"]):
        check(m.degrees(val),float(r[key]),.000001)
    forecasts.append(forecast)
    print(r["image"],"offset from DECam prediction %.3f arcsec"%norm(residuals(w,[datum(r)],False)))

def distance(pair):
    (a,b),(c,d) = pair
    return arc*m.hypot((c-a)*m.cos((b+d)/2),d-b)

minutes = 1440*(float(cfht[-1]["mjd"])-float(cfht[-2]["mjd"]))
observed = distance([datum(r)[2:4] for r in cfht[-2:]])
predicted = distance(forecasts[-2:])
print(f"2015 pair, {minutes:.2f} minutes, measured {observed:.3f}″, predicted {predicted:.3f}″")
x,C,el,sigma,chi,rms = solution("DECam + CFHT/MegaCam",both,report,[4,6,6,5,3,3,4])
for r,expected in zip(cfht,report["cfht"]):
    assert r["image"]==expected["image"] and expected["used_in_joint"]
    for res,key in zip(residuals(x,[datum(r)],False),("joint_E_as","joint_N_as")):
        check(res,expected[key],.00001)
trial = refit([r for r in both if r.get("image")!="1715382p"])
without = f"{trial[2][0]:.3f} ± {trial[3][0]:.3f} AU"
print("Without the May 22, 2014 CFHT position, a =",without)
n = m.degrees(m.sqrt(mu/el[0]**3))
print("Mean motion (deg/day)",n,"epoch JD TDB",epoch+2400000.5)

# Within Skydex, also validate the quoted results and chronological viewer data.
article = root.parent.parent/(root.name+".md")
if article.is_file():
    text = article.read_text(encoding="utf-8")
    labels = [f"{len(both)} positions on {len(nights(both))} nights",f"{span:,.2f} days",
              f"{rms:.3f}″ per coordinate",f"{rms*m.sqrt(2):.3f}″ radial RMS",
              f"χ² = {chi:.3f} for {2*len(both)-6} degrees of freedom",
              f"{el[0]:.4f} ± {sigma[0]:.4f} AU",f"{el[1]:.6f} ± {sigma[1]:.6f}",
              f"{el[2]:.6f}° ± {sigma[2]:.6f}°",f"{el[6]:.4f} ± {sigma[6]:.4f} AU",
              f"{observed:.3f}″",f"{minutes:.2f} minutes",f"{predicted:.3f}″",without]
    for label in labels:
        assert label in text,label
    assert text.count(f"{el[0]:.4f} ± {sigma[0]:.4f} AU")==3,"joint semimajor axis must match in claim, summary and Results"
    for key,v in zip(["a","e","i","node","peri","M0","n","epoch"],
                     el[:6]+[n,epoch+2400000.5]):
        actual = float(text.split("\n    "+key+": ",1)[1].splitlines()[0])
        check(actual,v,1e-10 if key=="n" else 1e-6)
    jd = text.split("  obs_jd:\n",1)[1].split("reproduce:",1)[0]
    assert jd.splitlines()==[f'    - {float(r["mjd"])+2400000.5:.8f}' for r in both]
    for k,field in [("ra","ra_deg"),("dec","dec_deg"),("mjd","epoch_mjd")]:
        check(float(text.split("\n  "+field+": ",1)[1].splitlines()[0]),float(both[0][k]),5.1e-8)
    stamps = [max((r for r in rows if r["obsTime"].startswith(day)),
                  key=lambda r:float(r["snr"])) for day in nights(rows)] + cfht
    assert text.count("      crosshair: [0.5, 0.5]")==len(stamps)
    for r in sorted(stamps,key=lambda row:row["obsTime"]):
        if r["stn"]=="W84":
            name = r["det_id"]
            camera = "DECam "+r["extname"]+" "+("i" if r["band"]=="Si" else "VR")
        else:
            name = r["image"]
            camera = "CFHT/MegaCam ext "+r["ext"]+" "+r["filter"]
        label = r["obsTime"][:16].replace("T"," ")+f' UTC · {camera} ({float(r["snr"]):.1f}σ)'
        assert "fov_arcsec: "+r["fov_arcsec"] in text
        assert f'/{name}.webp"\n      label: "{label}"\n      crosshair: [0.5, 0.5]' in text
    print("Checked article values, viewer orbit, 31 chronological UTC dates and 11 stamp labels and crosshairs")
print("PASS")
