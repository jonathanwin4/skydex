"""Offline consistency checks for the four published linkage trials. Python 3.10+."""
import csv
import json
import math
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(test, item):
    if not test:
        raise ValueError(f'Check {item}')


def read(file, name=None):
    with (ROOT / file).open(newline='', encoding='utf8') as f:
        return [r for r in csv.DictReader(f) if name is None or r['candidate'] == name]


def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf8'))


def time(s):
    return datetime.fromisoformat(s.rstrip('Z'))


def distance(ra, dec, x, y):
    ra, dec, x, y = map(math.radians, map(float, (ra, dec, x, y)))
    h = math.hypot(math.sin((y - dec)/2), math.sqrt(math.cos(dec)*math.cos(y))*math.sin((x - ra)/2))
    return 7200 * math.degrees(math.asin(min(1., h)))


def compare_line(line, r, name):
    check(len(line) == 80 and line[77:] == r['stn'], line)
    label = r['trkSub'] if r['source'] == 'ITF' else name.replace('-', '')
    check(line[:12].strip() == label, label)
    y, m, d = line[15:32].split()
    t = datetime(int(y), int(m), 1) + timedelta(days=float(d) - 1)
    a, b, c = map(float, line[32:44].split())
    u, v, w = map(float, line[45:56].split())
    ra = 15 * (a + b/60 + c/3600)
    dec = (-1 if line[44] == '-' else 1) * (u + v/60 + w/3600)
    check(abs((t - time(r['utc'])).total_seconds()) < .044, r['utc'])
    check(distance(ra, dec, r['RA_deg'], r['Dec_deg']) < .021, line)
    if r['source'] == 'ITF':
        return (label, line[15:32].strip(), r['stn'])


def rms(rows, key):
    xy = [(float(o[key + '_E_as']), float(o[key + '_N_as'])) for o in rows]
    for r, (x, y) in zip(rows, xy):
        check(abs(math.hypot(x, y) - float(r[key + '_radial_as'])) < 1e-8, r['id'])
    return math.sqrt(sum(x*x + y*y for x, y in xy) / len(xy))


def validate():
    data, receipts = load('orbits.json'), load('itf-groups.json')
    cats = read('catalog.csv')
    check(set(data) == set(receipts) == {r['candidate'] for r in cats} and len(cats) == 4, 'catalogue')
    seen_itf, seen_frames, seen_ids = set(), set(), set()
    total_groups = total_catalogue = total_archive = 0
    for cat in cats:
        name = cat['candidate']
        rows = read('observations.csv', name)
        itf = [r for r in rows if r['source'] == 'ITF']
        new = [r for r in rows if r['source'] != 'ITF']
        check([len(itf), len(new), len(rows)] == [int(cat[k]) for k in ('ITF','archive','total')], name)
        check(rows[0]['utc'] == cat['first_utc'] and rows[-1]['utc'] == cat['last_utc'], name)
        lines = (ROOT / (name + '.txt')).read_text(encoding='ascii').splitlines()
        groups = {}
        for i, (line, r) in enumerate(zip(lines, rows, strict=True)):
            check(int(r['row']) == i+1, (name, i))
            item = compare_line(line, r, name)
            if item:
                check(r['obsID'] and r['obsID'] not in seen_itf, r['obsID'])
                check(r['mpc_id'] not in seen_ids and r['mpc_id'] not in ['323032606', '323032607'], name)
                seen_itf.add(r['obsID'])
                seen_ids.add(r['mpc_id'])
                groups.setdefault(r['id'], set()).add(item)
            else:
                check(not r['obsID'] and not r['mpc_id'], r['id'])
        rc = receipts[name]
        check(len(itf) == rc['observation_count'] and rc['mpc_identifications_received_utc'].endswith('Z'), name)
        reps = {tuple(r) for r in rc['group_representatives']}
        check(len(reps) == len(groups) == rc['station_date_label_groups'], name)
        check(all(len(g & reps) == 1 for g in groups.values()), name)
        check(set(cat['tracklet_labels'].split()) == {r['trkSub'] for r in itf}, name)
        total_groups += len(groups)
        total_catalogue += len(itf)
        total_archive += len(new)
        frames = read('frames.csv', name)
        lookup = {r['frame']: r for r in frames}
        mem = read('membership.csv', name)
        check({m['id'] for m in mem} == {r['id'] for r in new}, name)
        check({r['frame'] for r in frames if r['science'] == '1'} == {m['frame'] for m in mem}, name)
        check(len(mem) == int(cat['science_frames']), name)
        for r in new:
            parts = [m for m in mem if m['id'] == r['id']]
            check(len(parts) == int(r['n_science']), r['id'])
            check(abs(sum(float(m['weight']) for m in parts) - 1) < 1e-8, r['id'])
            lag = 0.
            for m in parts:
                frame = lookup[m['frame']]
                check(frame['sha256'] not in seen_frames, m['frame'])
                seen_frames.add(frame['sha256'])
                check(set(m['references'].split()) <= lookup.keys(), m['frame'])
                check(abs((time(frame['utc']) - time(m['utc'])).total_seconds()) < .002, m['frame'])
                lag += float(m['weight']) * (time(m['utc']) - time(r['utc'])).total_seconds()
            check(abs(lag) < .002, r['utc'])
        if name == 'S-1567BD':
            for r in new:
                g = [m for m in mem if m['id'] == r['id']]
                check(all(set(m['references'].split()) <= {k['frame'] for k in g} for m in g), r['id'])
        before, after = rms(new, 'itf_only'), rms(rows, 'final')
        for tag, sample, err in [('itf_only', itf, rms(itf, 'itf_only')), ('joint', rows, after)]:
            fit = data[name][tag]
            check(len(sample) == fit['positions'] and abs(err - fit['rms']) < 1e-7, (name, tag))
            check(len(fit['state']) == 6 and all(len(q) == 6 for q in fit['covariance']), name)
            check(abs(err - float(cat['itf_rms_as' if tag == 'itf_only' else 'joint_rms_as'])) < 1e-7, name)
        check(abs(before - float(cat['forecast_archive_rms_as'])) < 1e-7, name)
        near = read('nearest.csv', name)
        check({(r['source'],r['row']) for r in near} == {(s,r['row']) for s in ['JPL','MPC'] for r in rows}, name)
        for rec in near:
            r = rows[int(rec['row']) - 1]
            d = distance(r['RA_deg'], r['Dec_deg'], rec['ra'], rec['dec'])
            check(abs(float(rec['sep_as']) - d) < .001 and (r['mpc_id'] or r['id']) == rec['id'], name)
        t = [time(r['utc']) for r in rows]
        check(t == sorted(t), name)
        gaps = [(b-a).total_seconds()/86400 for a,b in zip(t,t[1:])]
        check(1 + sum(g>.5 for g in gaps) == int(cat['nights']), name)
        cuts = [0] + [i+1 for i,g in enumerate(gaps) if g>140.] + [len(t)]
        folds = read('seasons.csv', name)
        check(len(folds) == len(cuts)-1 == int(cat['seasons']), name)
        for f, a, b in zip(folds,cuts,cuts[1:]):
            check(list(map(int, f['row_numbers'].split())) == list(range(a+1,b+1)), f)
            check(int(f['positions']) == b-a and float(f['peak_as']) >= float(f['radial_rms_as']), f)
        high = max(float(f['radial_rms_as']) for f in folds)
        print(f'{name:10} {len(itf):2} ITF + {len(new):2} archive, {len(mem):2} frames, '
              f'archive forecast {before:.3f}, joint {after:.3f}, worst season {high:.3f} arcsec')
    check(len(read('observations.csv')) == 100, 'input')
    check((total_groups,total_catalogue,total_archive,len(seen_frames)) == (34,70,30,61), 'totals')
    tests = read('shifted.csv')
    valid = [r for r in tests if r['status']=='finished']
    check(len(tests)==64 and len(valid)==61 and all(r['comparable']=='0' for r in valid), 'offsets')
    print('100 positions, 34 tracklets, 61 science frames. 21 season tests. '
          '61 completed offsets, 3 unresolved.')


if __name__ == '__main__':
    validate()
