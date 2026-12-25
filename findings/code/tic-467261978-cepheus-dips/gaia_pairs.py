"""TIC 467261978. Compare paired Gaia DR4 field crossings. See GAIA.md."""
import argparse
import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.optimize import linear_sum_assignment

P = 0.4199259637661
EPOCH = 59000.19413089
IDS = {'B': 2194724616067294848, 'K': 2194724581705501824,
       'L': 2194724611765518336, 'M': 2194724375547074048}
# Gaia DR4 gaia_source coordinates, bright B and faint 2194724616067294720.
B_RA, B_DEC = 307.7975326651659, 60.59640424582402
F_RA, F_DEC = 307.79772138740145, 60.596391038570474
VECTOR = 3.6e6 * np.array([(F_RA-B_RA)*np.cos(np.radians(B_DEC)), F_DEC-B_DEC])


def phase(t, p=P):
    return ((t - EPOCH) / p + .5) % 1 - .5


def read_gaia(root, key, kind, fetch):
    path = root / f'gaia{key}{kind}.ecsv'
    url = 'https://gea.esac.esa.int/data-server/data?' + urlencode({
        'RETRIEVAL_TYPE': 'EPOCH_' + kind, 'ID': IDS[key], 'RELEASE': 'Gaia DR4',
        'LINKING_PARAMETER': 'SOURCE_ID', 'FORMAT': 'ECSV', 'DATA_STRUCTURE': 'DATAMODEL_GAIA'})
    if not path.exists():
        if not fetch:
            raise FileNotFoundError(f'Provide {path} from {url} or use --fetch')
        root.mkdir(exist_ok=True, parents=True)
        print('Reading', url)
        with urlopen(url, timeout=120) as response:
            raw = response.read(8_000_001)
        if len(raw) > 8_000_000 or not raw.startswith(b'# %ECSV'):
            raise ValueError(f'Expected Gaia ECSV for {path}')
    else:
        raw = path.read_bytes()
    lines = raw.decode().splitlines()
    rows = list(csv.DictReader(line for line in lines if not line.startswith('#')))
    if not rows or any(int(row['source_id']) != IDS[key] for row in rows):
        raise ValueError(f'Wrong or empty Gaia response for {path}')
    result = {int(row['transit_id']):row for row in rows}
    if len(result) != len(rows):
        raise ValueError('Repeated transit ID in single-source response')
    if not path.exists():
        path.write_bytes(raw)
    return result


def array(row, key):
    return np.array(json.loads(row[key]), dtype=float)


def fov(v):
    return 1 + ((v >> 15) & 3)


def extract(row):
    """Keep full, untruncated, no-gate 12-sample AF2–9 CCDs."""
    samples = array(row, 'af19_samples')
    widths = array(row, 'n_samp_al') * array(row, 'n_samp_ac')
    end = np.nancumsum(widths[1:]).astype(int)
    gates = array(row, 'gates')
    flags = array(row, 'ccd_acq_flags')
    angles = array(row, 'scan_pos_angle')
    size = array(row, 'sample_size_al')
    if int(row['g_class']) != 3 or not np.all(array(row, 'shape_af') == 11):
        return
    for j in range(2, 10):
        if widths[j] != 12 or gates[j] != 0 or flags[j] % 256 != 64:
            continue
        y = samples[end[j-2]:end[j-1]]
        if len(y) != 12 or not np.isfinite(y).all() or np.ptp(y) < 500:
            continue
        if not 58 < size[j] < 60 or not np.isfinite(angles[j]):
            continue
        # Find primary via a local quadratic interpolation of its maximum.
        y = y - min(y)
        k = int(np.argmax(y))
        if not 1 <= k <= 10:
            continue
        lo, pk, hi = y[k-1:k+2]
        if 2*pk-lo-hi <= 0:
            continue
        center = k + 0.5*(hi-lo)/(2*pk-lo-hi)
        yield j, (y, center, angles[j], size[j])


GRID = np.arange(12)


def two(y, x):
    """Sum the two pixels bracketing a fractional center."""
    k = np.clip(int(np.floor(x)), 0, 10)
    return y[k] + y[k+1]


def ratio(y, center, other):
    y = y - np.min(y)
    return two(y, other) / two(y, center)


def project(visit, obs, controls, vec):
    """Geometry check using constant translated copies of neighboring singles."""
    result = []
    for j, (y, origin, angle, span) in extract(obs):
        theta = np.radians(angle)
        d = (vec[0]*np.sin(theta) + vec[1]*np.cos(theta))/span
        other = origin + d
        # Allow centers up to 0.25 sample outside the two end samples.
        margin = min(origin, 11-origin, other, 11-other)
        if abs(d) < 3.5 or margin < -.25:
            continue
        raw = ratio(y, origin, other)
        synthetic = []
        for control in controls.values():
            if j not in control:
                continue
            cy, cx, _, _ = control[j]
            profile = CubicSpline(GRID-cx, cy, extrapolate=False)
            primary = np.nan_to_num(profile(GRID-origin))
            secondary = np.nan_to_num(profile(GRID-other))
            # Test a constant pair, the two ways to remove 0.15 primary units,
            # and a single source. Every case uses the actual sampling geometry.
            sims = [ratio(a*primary+b*secondary, origin, other)
                    for a, b in [(1,.47), (1,.32), (.85,.47), (1,0)]]
            synthetic.append(sims)
        if not synthetic:
            continue
        test = np.median(synthetic, axis=0)
        result.append(dict(visit=visit, ccd=j, angle=angle, shift=d*span,
                           margin=margin, refs=len(synthetic), ratio=raw,
                           constant=test[0], faint_loss=test[1], bright_loss=test[2],
                           single=test[3], residual=raw-test[0],
                           bright=two(y, origin), faint=two(y, other)))
    return result


def collect(astro, vec, stars):
    records = []
    for v, obs in sorted(stars['B'].items()):
        if v not in astro or not astro[v]['obs_time_bary_corr']:
            continue
        # Nearby captures share nearly the same observing geometry.
        controls = {}
        for key in 'KLM':
            ids = stars[key]
            closest = min(ids, key=lambda k: abs(v-k))
            ref = ids[closest]
            if abs(v-closest) < 2_000_000_000 and fov(closest) == fov(v) and ref['ccd_row'] == obs['ccd_row']:
                controls[key] = dict(extract(ref))
        records.extend(project(v, obs, controls, vec))
    return pd.DataFrame(records)


def collapse(ccds, tm, min_ccds=4):
    by = ccds.groupby('visit')
    v = by.median()
    v['n'] = by.size()
    v = v[v.n >= min_ccds].copy()
    v['t'] = tm.utc_proxy.loc[v.index]
    v['phase'] = phase(v.t)
    v['parity'] = np.rint((v.t-EPOCH)/P).astype(int) % 2
    v['fov'] = [fov(i) for i in v.index]
    v['epoch'] = np.where(v.t < 56900, 'early', 'later')
    v['class'] = np.select([abs(v.phase)<.05, abs(v.phase).between(.15,.40)],
                           ['dip','baseline'], default='other')
    return v.drop(columns='ccd')


def time_proxy(ast):
    """Use barycentric UTC as a proxy for the heliocentric clock."""
    records = []
    for visit, row in sorted(ast.items()):
        if not row['obs_time_bary_corr']:
            continue
        ns = np.nanmean(array(row, 'obs_time_tcb')[1:]) + float(row['obs_time_bary_corr'])
        tcb = 55197 + ns / 8.64e13
        dt = (tcb - 43144.0003725) * 86400 * 1.550519768e-8 + .0000655
        # TT minus UTC over the 2014–2020 interval. Ignore TDB−TT and the
        # difference between Sun-centered and barycenter-centered travel times.
        dt += 67.184 + int(tcb >= 57204) + int(tcb >= 57754)
        t = tcb - dt / 86400
        records.append(dict(visit=visit, utc_proxy=t))
    return pd.DataFrame(records).set_index('visit')


def twins(v):
    """Consecutive field 1 and 2 crossings, separated by 100–110 minutes."""
    pairs = []
    for i, a in v[v.fov == 1].iterrows():
        for j, b in v[v.fov == 2].iterrows():
            dt = 1440*(b.t-a.t)
            da = abs((b.angle-a.angle+180)%360 - 180)
            if not 100 < dt < 110 or da >= .5:
                continue
            if abs(a.phase) < .05 and abs(b.phase) >= .12:
                group, sign = 'dip1', -1
            elif abs(b.phase) < .05 and abs(a.phase) >= .12:
                group, sign = 'dip2', 1
            elif min(abs(a.phase),abs(b.phase)) >= .12:
                group, sign = 'control', 1
            else:
                group, sign = 'shoulder', 1
            first, second = (a,b) if sign == 1 else (b,a)
            pairs.append(dict(visit1=i, visit2=j, epoch=a.epoch, group=group,
                              minutes=dt, angle_difference_deg=da,
                              phase1=a.phase, phase2=b.phase, ratio1=a.ratio,
                              ratio2=b.ratio, delta_ratio=second.ratio-first.ratio,
                              delta_geometry=second.constant-first.constant,
                              delta_residual=second.residual-first.residual,
                              bright_pct=100*(second.bright/first.bright-1),
                              faint_pct=100*(second.faint/first.faint-1)))
    result = pd.DataFrame(pairs)
    assert len(set(result.visit1) | set(result.visit2)) == 2*len(result)
    return result


def match_fov(v):
    data = []
    for (epoch, f), z in v.groupby(['epoch', 'fov']):
        dips = z[z['class']=='dip']
        baselines = z[z['class']=='baseline']
        if not len(dips):
            continue
        # Match without replacement to the same sign of scan projection,
        # minimizing a scaled distance in projected separation and edge margin.
        sep = np.subtract.outer(dips['shift'].to_numpy(), baselines['shift'].to_numpy())
        edge = np.subtract.outer(dips.margin.to_numpy(), baselines.margin.to_numpy())
        cost = (sep/60)**2 + edge**2
        cost[np.outer(dips['shift'],baselines['shift'])<0] = 1e6
        di, bi = linear_sum_assignment(cost)
        for i, j in zip(di,bi):
            a, b = dips.iloc[i], baselines.iloc[j]
            data.append(dict(visit_dip=a.name, visit_base=b.name, epoch=epoch, fov=f,
                             d_mas=a['shift'], b_mas=b['shift'], d_margin=a.margin, b_margin=b.margin,
                             delta_ratio=a.ratio-b.ratio, delta_residual=a.residual-b.residual))
    return pd.DataFrame(data)


def summary(v, label):
    a, b = v[v['class']=='dip'], v[v['class']=='baseline']
    return dict(test=label, n_dip=len(a), n_base=len(b),
                dip_min=a.ratio.min(), dip_max=a.ratio.max(), dip_med=a.ratio.median(),
                base_min=b.ratio.min(), base_max=b.ratio.max(), base_med=b.ratio.median(),
                constant_dip=a.constant.median(), constant_base=b.constant.median(),
                faint_synthetic_dip=a.faint_loss.median(), bright_synthetic_dip=a.bright_loss.median(),
                max_residual_dip=a.residual.max(), min_residual_base=b.residual.min())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', default=Path('gaia_data'), type=Path)
    parser.add_argument('--fetch', action='store_true', help='Download missing Gaia ECSV files')
    parser.add_argument('--out', type=Path, help='Write regenerated tables here')
    args = parser.parse_args()
    astro = read_gaia(args.data, 'B', 'ASTROMETRY', args.fetch)
    stars = {key: read_gaia(args.data, key, 'IMAGE', args.fetch) for key in IDS}
    tm = time_proxy(astro)
    cc = collect(astro, VECTOR, stars)
    v = collapse(cc, tm)
    pairs = twins(v)
    matched = match_fov(v)
    print('B windows and direct times', len(stars['B']), len(tm))
    print('Projected vector E,N (mas)', VECTOR)
    print('Period (d) and epoch (HMJD UTC)', P, EPOCH)
    for name, part in [('all',v), ('early',v[v.epoch=='early']), ('later',v[v.epoch=='later'])]:
        print(summary(part,name))
    for edge in [0, .5, 1]:
        print(summary(collapse(cc[cc.margin>=edge],tm), f'edge margin >= {edge}'))
    for nref in [2,3]:
        print(summary(collapse(cc[cc.refs>=nref],tm), f'>= {nref} controls'))
    print(v.groupby(['class','fov']).ratio.agg(['size','min','median','max']))
    print(v.groupby(['class','parity']).ratio.agg(['size','min','median','max']))
    print('Same-field contrasts', matched.delta_ratio.describe())
    print('Paired visits',pairs.groupby(['epoch','group']).size())
    tests = pairs[pairs.group.isin(['dip1','dip2'])]
    for group in [tests, tests[tests.epoch=='later']]:
        print(group[['minutes','angle_difference_deg','delta_ratio','delta_geometry',
                     'delta_residual','bright_pct','faint_pct']].agg(['count','min','median','max']).T)
    controls = pairs[pairs.group=='control']
    print('Max absolute ratio change outside dip', controls.delta_ratio.abs().max())
    print('Shoulder pair',pairs[pairs.group=='shoulder'].delta_ratio.to_list())
    for p in [.419926270, .419926206]:
        print('Spacing and changed dip labels', p, ((abs(phase(v.t,p))<.05)!=(abs(v.phase)<.05)).sum())
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
        pairs.to_csv(args.out/'gaia_pairs.csv',index=False,float_format='%.14g')
        v.reset_index().to_csv(args.out/'gaia_visits.csv',index=False,float_format='%.14g')


if __name__ == '__main__':
    main()

