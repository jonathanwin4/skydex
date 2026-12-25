#!/usr/bin/env python3
"""Declinations in the Hebrew star list for 1392. Python 3, standard library.
Input angles and all output angles except the two obliquity endpoints are
in arcminutes. Trigonometric operations use radians. MIT, Joshua Wicoff 2026.
"""
from pathlib import Path
from statistics import median, mean
from math import acos, asin, atan, atan2, cos, sin, tan, pi, sqrt, hypot
import csv
import hashlib
import sys

ROOT = Path(__file__).resolve().parent
RAD = pi / 10800.0
EPS = 1413
METHODS = ['ordinary', 'double', 'RA_argument', 'sum_only', 'divisor_only',
           'one_harmonic', 'two_harmonics', 'rounded_first']


def inputs():
    data, earlier, variants = {}, {}, {}
    with (ROOT / 'positions.csv').open(encoding='utf8') as f:
        for r in csv.DictReader(f):
            i = int(r['row'])
            assert i not in data
            data[i] = tuple(int(r[k]) for k in ('longitude','latitude','declination'))
            earlier[i] = (int(r['BH_longitude']) + 260, int(r['BH_latitude']), data[i][2])
    assert list(data) == list(range(1,25))
    with (ROOT / 'variant_D.csv').open(encoding='utf8') as f:
        for r in csv.DictReader(f):
            i = int(r['row'])
            variants.setdefault(i, [])
            if r['other_D']:
                variants[i].append(int(r['other_D']))
    return data, earlier, variants


def predict(lon, lat, eps=EPS):
    l, b, e = lon*RAD, lat*RAD, eps*RAD
    u = asin(sin(e)*sin(l))
    t = atan(tan(e)*sin(l))
    A = atan2(cos(e)*sin(l), cos(l))
    def rotation(x):
        return asin(cos(e)*sin(b) + sin(e)*cos(b)*sin(x)) / RAD
    def formula(x,y):
        return asin(cos(e)*sin(b+x)/cos(y)) / RAD
    q = tan(e/2)**2
    a1 = l - q*sin(2*l)
    a2 = a1 + q*q*sin(4*l)/2
    ur = round(u/RAD)*RAD
    assert abs(rotation(l)-formula(t,t)) < 1e-8
    assert abs(rotation(A)-formula(u,u)) < 1e-8
    return [rotation(l), formula(u,u), rotation(A), formula(u,t), formula(t,u),
            rotation(a1), rotation(a2), formula(ur,ur)]


def residuals(data, eps=EPS):
    return {i: [x-d for x in predict(l,b,eps)] for i,(l,b,d) in data.items()}


def summary(res):
    a = list(map(abs,res))
    return [len(a), median(a), mean(a), sqrt(mean(x*x for x in a)), max(a),
            *(sum(x<=r for x in a) for r in (1,2,5,10))]


def intervals(triple, radius=2):
    """Break [0,90] at every crossing of either edge of the tolerance band.
    Return closed intervals in degrees. Explicitly handle point contacts.
    Valid for the present data with |D|+radius < 90 degrees and R>0.
    """
    l,b,d = [v*RAD for v in triple]
    a, c = sin(b), cos(b)*sin(l)
    R, phase = hypot(a,c), atan2(c,a)
    ends = {0., pi/2}
    for z in (d-radius*RAD, d+radius*RAD):
        h = sin(z)/R
        if abs(h) <= 1:
            for s in (-1,1):
                for k in range(-1,2):
                    x = phase + s*acos(h) + 2*k*pi
                    if 0 < x < pi/2:
                        ends.add(x)
    def inside(x):
        return abs(asin(a*cos(x)+c*sin(x))-d)/RAD <= radius+1e-8
    pts = sorted(ends)
    pieces = [(x,y) for x,y in zip(pts,pts[1:]) if inside((x+y)/2)]
    pieces += [(x,x) for x in pts if inside(x) and not any(p<=x<=q for p,q in pieces)]
    return [(x*180/pi,y*180/pi) for x,y in sorted(pieces)]


def overlaps(data, radius):
    bands = {i:intervals(row,radius) for i,row in data.items()}
    endpoints = sorted({x for spans in bands.values() for pair in spans for x in pair})
    # A maximum of a collection of closed intervals occurs at an endpoint.
    def cover(x):
        return [i for i,spans in bands.items() if any(p<=x<=q for p,q in spans)]
    candidates = [(len(cover(x)),x,cover(x)) for x in endpoints]
    n,x,ids = max(candidates)
    return bands,n,x,ids


def emit(folder,name,cols,rows):
    def fmt(x):
        return f'{x:.10f}' if isinstance(x,float) else x
    with (folder / (name+'.csv')).open('w',newline='',encoding='utf8') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(cols)
        for line in rows:
            wr.writerow(map(fmt,line))


def main(folder):
    folder.mkdir(exist_ok=True)
    data, earlier, var = inputs()
    err = residuals(data)
    quiet = [i for i in data if i not in var and i!=2]
    # The D-variant filter concerns outputs alone. Also omit ambiguous no. 2.
    assert quiet == [3,5,6,7,10,15,16,18,19,21,22]
    cases = [('printed',data), ('earlier',earlier),
             ('printed_no_listed_D_change', {i:data[i] for i in quiet}),
             ('earlier_no_listed_D_change', {i:earlier[i] for i in quiet}),
             ('without_15',{i:r for i,r in data.items() if i!=15})]
    for j in range(4):
        cases.append(('quadrant_'+str(j+1), {i:r for i,r in data.items() if r[0]//5400==j}))
        cases.append(('omit_quadrant_'+str(j+1), {i:r for i,r in data.items() if r[0]//5400!=j}))
    for i in data:
        cases.append((f'omit_row_{i:02d}', {j:r for j,r in data.items() if j!=i}))
    scores, details = [], []
    for label,rows in cases:
        for e in ([1412,1413,1413.5,1414,1415] if label=='printed' else [EPS]):
            r = residuals(rows,e)
            for k,name in enumerate(METHODS[:8 if label=='printed' else 2]):
                v = [x[k] for x in r.values()]
                wins = sum(abs(x[k])<abs(x[0]) for x in r.values())
                scores.append([label,e,name,*summary(v),wins,' '.join(map(str,rows))])
            if label in ('printed','earlier') and e==EPS:
                for i,(l,b,d) in rows.items():
                    details.append([label,i,l,b,d,d+r[i][0],d+r[i][1],*r[i],
                                    int(i in quiet),int(abs(r[i][1])<abs(r[i][0]))])
    emit(folder,'residuals',['sample','row','longitude','latitude','D','ordinary_D','double_D',
                          *['error_'+n for n in METHODS],'D_filter','double_closer'],details)
    emit(folder,'scores',['sample','epsilon','method','n','median_abs','mean_abs','rms','max_abs',
                          'within_1','within_2','within_5','within_10','beats_ordinary','rows'],scores)
    # Stress the D readings without modifying either set of input positions.
    changes=[]
    for name,rows in cases[:2]:
        for i,(l,b,d) in rows.items():
            x,y = predict(l,b)[:2]
            alts = [d]+var.get(i,[])
            changes.append([name,i,' '.join(map(str,alts)),
                           min(abs(x-t)-abs(y-t) for t in alts),
                           max(abs(y-t) for t in alts),min(abs(x-t) for t in alts)])
    emit(folder,'choices',['sample','row','D_options','min_paired_gain','worst_double','best_ordinary'],changes)
    # Illustrations from pp. 204 and 208, not repairs to the main data.
    examples = [(15,10118,1380,1950),(21,17482,1740,424)]
    emit(folder,'illustrations',['row','longitude','latitude','D','error_ordinary','error_double'],
         ([i,l,b,d,*[z-d for z in predict(l,b)[:2]]] for i,l,b,d in examples))
    bands, peaks = [], []
    for radius in (1,2,5,10):
        table,n,x,ids=overlaps(data,radius)
        for i,spans in table.items():
            for low,high in spans or [('', '')]:
                bands.append([radius,i,low,high])
        peaks.append([radius,n,x,' '.join(map(str,ids))])
    emit(folder,'intervals',['radius','row','low_deg','high_deg'],bands)
    emit(folder,'maxima',['radius','maximum','one_endpoint_deg','rows'],peaks)
    # The use of endpoints above is continuous, not a grid search.
    for j in (0,1):
        print(METHODS[j],summary([v[j] for v in err.values()]))
    print('Improved:',sum(abs(v[1])<abs(v[0]) for v in err.values()))
    print('Double misses at 2 arcmin:',[i for i,v in err.items() if abs(v[1])>2])
    print('Ordinary maxima over all common tilts 0 to 90 degrees:',peaks)
    assert abs(median(abs(v[1]) for v in err.values())-0.94805651) < 1e-7
    assert abs(median(abs(v[0]) for v in err.values())-20.2620607011) < 1e-7


def check():
    for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
        target,name=line.split('  ',1)
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=target:
            raise SystemExit('Checksum mismatch: '+name)
    print('Packaged checksums verified.')


if __name__ == '__main__':
    if sys.argv[1:]==['--check']:
        check()
    elif not sys.argv[1:]:
        main(ROOT/'results')
    else:
        raise SystemExit('Usage: python3 reproduce.py [--check]')
