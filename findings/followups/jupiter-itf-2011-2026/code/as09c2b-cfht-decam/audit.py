"""Offline numerical checks for the as09c2b follow-up, using the parent files and local tables."""
import csv, json, math
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
PARENT=HERE.parents[3]/'code'/'jupiter-itf-2011-2026'
if not __debug__: raise RuntimeError('Use Python without -O to enable checks')

def table(name):
    with (HERE/name).open(encoding='utf-8',newline='') as handle:
        return list(csv.DictReader(handle))

def rms(v):
    return math.sqrt(sum(t*t for t in v)/len(v))

def mjd(s):
    t=datetime.fromisoformat(s.replace('Z','+00:00'))
    return (t-datetime(1858,11,17,tzinfo=timezone.utc)).total_seconds()/86400

def vec(x,k):
    return math.hypot(float(x[k+'_E_as']),float(x[k+'_N_as']))

def known(y,v,eps=.000501):
    assert abs(y-v)<eps,(y,v)

def weighted(rows,n):
    weights=[int(r[n])for r in rows]
    assert sum(weights)==17
    return math.sqrt(sum(float(r['rms'])**2*w for r,w in zip(rows,weights))/17)

def check_precovery(extra, pred, selection):
    """Measure motion on the first night and check the stricter subset."""
    by_id = {r['id']: r for r in extra}
    residual = {r['id']: r for r in pred}
    assert len(residual) == len(by_id) == 33
    assert len({r['id'] for r in selection}) == 72
    assert len({r['utc'][:10] for r in selection}) == 20
    assert {r['id'] for r in selection if r['eligible'] == 'trial'} == by_id.keys()
    assert all(r['eligible'] in ('trial', 'reserve') for r in selection)
    trial = [r for r in selection if r['eligible'] == 'trial']
    for row in trial:
        m = by_id[row['id']]
        assert row['utc'][:10] == m['utc'][:10]
        known(float(row['snr']), float(m['signal_score']))
    for cut, minimum, n, nights, expected in ((3., 1, 29, 11, .484), (3.5, 2, 19, 6, .499)):
        strong = [r for r in trial if float(r['snr']) >= cut]
        sizes = Counter(r['utc'][:10] for r in strong)
        keep = [r for r in strong if sizes[r['utc'][:10]] >= minimum]
        assert len(keep) == n and len({r['utc'][:10] for r in keep}) == nights
        assert min(r['utc'][:10] for r in keep) == '2003-02-24'
        rv = rms([float(residual[r['id']]['radial_as']) for r in keep])
        known(rv, expected)
        print(f'S/N >= {cut}, at least {minimum} per night, {n} on {nights} nights, K RMS {rv:.6f} arcsec')
    for last, duration, distance, forecast, error in (
            ('691385p', 14.959, 3.450, 3.498, .112), ('691391p', 34.872, 8.074, 8.145, .164)):
        a, b = by_id['691381p'], by_id[last]
        c, d = residual[a['id']], residual[b['id']]
        minutes = (mjd(b['utc']) - mjd(a['utc'])) * 1440
        cos_dec = math.cos(math.radians((float(b['Dec_deg']) + float(a['Dec_deg'])) / 2))
        obs = ((float(b['RA_deg']) - float(a['RA_deg'])) * cos_dec * 3600,
               (float(b['Dec_deg']) - float(a['Dec_deg'])) * 3600)
        diff = tuple(float(d[k]) - float(c[k]) for k in ('east_as', 'north_as'))
        measured, predicted, mismatch = math.hypot(*obs), math.dist(obs, diff), math.hypot(*diff)
        known(minutes, duration)
        known(measured, distance)
        known(predicted, forecast)
        known(mismatch, error)
        print(f'691381p to {last} in {minutes:.3f} min, observed {measured:.4f}, K {predicted:.4f}, vector error {mismatch:.4f} arcsec')
    decam = [r for r in pred if r['station'] == 'W84']
    for key, average in [('east_as', .35), ('north_as', .41)]:
        known(sum(float(r[key]) for r in decam)/len(decam), average, .005)


def check_seasons(matched, resolved):
    """The pooled statistic can hide a single influential season."""
    for name, rows, field, first, second in (
        ('Resolved', [r for r in resolved if r['tag'] == 'original'], 'model', 'original', 'joint'),
        ('Point mass', [r for r in matched if r['mode'] == 'season'], 'branch', 'input', 'MLJ01')):
        def scores(key):
            return {r.get('first', r.get('test')): float(r['rms']) for r in rows if r[field] == key}
        old, new = scores(first), scores(second)
        assert len(old) == 4 and old.keys() == new.keys()
        better = [k for k in old if new[k] < old[k]]
        assert better == (['2022-08-30'] if name == 'Resolved' else [])
        for season in sorted(old):
            print(f'{name}, withheld {season}, ITF {old[season]:.3f}, extended {new[season]:.3f} arcsec')


def main():
    orig=[r for r in table(PARENT/'observations.csv') if r['case']=='K']
    m=json.loads((PARENT/'orbits.json').read_text())['solutions']['K']
    assert m['primary_tracklet']=='as09c2b'
    base=table('local-residuals.csv')
    itf=[r for r in base if r['source']=='ITF']
    assert len(itf)==len(orig)==17 and len(set(r['utc'][:10] for r in itf))==8
    assert len({(r['trkSub'],r['utc'][:10],r['stn']) for r in itf})==8
    projection=table('case-k.csv')
    control=[r for r in projection if r['scope']=='control']
    assert len(control)==17
    for a,b,c in zip(orig,itf,control):
        assert a['trkSub']==b['trkSub']==c['id'] and a['station']==b['stn']==c['station']
        known(float(a['mjd_utc']),mjd(b['utc']),1.e-7)
        known(float(c['mjd_utc']),mjd(b['utc']),1.e-7)
        known(math.hypot(*[float(a[k+'_oc_arcsec'])-float(c[k+'_as']) for k in ('east','north')]),0.,.00002)
    original_rms=rms([float(v['radial_as']) for v in control])
    known(original_rms,float(m['radial_rms_arcsec']),.00001)
    print(f'K control, 17 original positions. RMS {original_rms:.6f} arcsec')
    extra=table('additions.csv')
    targets={x['id']for x in extra}
    assert len(extra)==len(targets)==33 and len(base)==50
    assert len({r['utc'][:10]for r in extra})==11 and len({r['utc'][:10] for r in base})==19
    assert {r['id']for r in base if r['source']!='ITF'}==targets
    assert Counter((r['source'],r['utc'][:4])for r in extra)=={('MegaCam','2003'):16,('MegaCam','2011'):3,('DECam','2017'):14}
    assert len([x for x in extra if float(x['signal_score'])<3])==4
    select=table('selection.csv')
    assert len(select)==72 and {r['id']for r in select if r['eligible']=='trial'}==targets
    assert all(r['id'] in targets for r in select if r['eligible']!='reserve')
    assert {r['target']for r in table('comparison-fields.csv') if r['displayed']=='True'}==targets
    frames={r['id']:r for r in table('frames.csv')}
    assert len(frames)==38 and {r['reference']for r in table('comparison-fields.csv') if r['displayed']=='True'}<=frames.keys()
    pred=[r for r in projection if r['scope']=='addition']
    assert len(pred)==33
    for r,w in zip(extra,pred):
        assert r['id']==w['id'] and r['stn']==w['station']
        known(float(w['mjd_utc']),mjd(r['utc']),1e-7)
        assert len(frames[r['id']]['sha256'])==64
        known(math.hypot(float(w['east_as']),float(w['north_as'])),float(w['radial_as']),2e-7)
    for lab,expected in [('T14',.376),('W84',.595),('all',.481)]:
        z=[float(w['radial_as']) for w in pred if lab=='all' or w['station']==lab]
        known(rms(z),expected)
        print(f'{lab} {len(z)} positions vs fixed K. RMS {rms(z):.6f}, maximum {max(z):.6f} arcsec')
    known(max(float(w['radial_as']) for w in pred),.879)
    check_precovery(extra, pred, select)
    full=json.loads((HERE/'fits.json').read_text())
    for a,k,t in [(itf,'itf_only',.222),(extra,'itf_only',.516),(base,'final',.304)]:
        val=rms([vec(r,k)for r in a]);known(val,t)
        if a is base:known(val,full['joint']['rms'],1.e-7)
        print(f'Local {k}, {len(a)} positions, RMS {val:.6f} arcsec')
    nights=table('motion.csv')
    assert len(nights)==11 and sum(int(r['count']) for r in nights)==33
    q=next(r for r in nights if r['date']=='2017-03-26')
    a,b=[next(r for r in extra if r['id']==q[k]) for k in ['start','finish']]
    ra1,d1,ra2,d2=[math.radians(float(r[k]))for r in [a,b] for k in ['RA_deg','Dec_deg']]
    sep=math.degrees(2*math.asin(math.sqrt(math.sin((d2-d1)/2)**2+math.cos(d1)*math.cos(d2)*math.sin((ra2-ra1)/2)**2)))*3600
    known(sep,float(q['observed_as']),.001)
    known((mjd(b['utc'])-mjd(a['utc']))*1440.,134.9,.01)
    tests=table('withheld.csv')
    seasons=[float(t['rms']) for t in tests if t['mode']=='season']
    assert len(seasons)==8
    known(max(seasons),.549)
    for station,expected in [('T14',.498),('W84',.294)]:
        known(float(next(t['rms']for t in tests if t['mode']=='instrument' and t['group']==station)),expected)
    matched=table('matched-tests.csv')
    resolved=full['resolved_dynamics']['omissions']
    for branch,key,prior,extended in [('input','original',.321,.907),('MLJ01','joint',.404,.461)]:
        point=weighted([r for r in matched if r['mode']=='season' and r['branch']==branch],'held')
        detailed=weighted([r for r in resolved if r['tag']=='original' and r['model']==key],'n')
        known(point,prior);known(detailed,extended)
        print(f'Four original seasons withheld, {branch}. Point mass {point:.3f}, resolved {detailed:.3f} arcsec')
    check_seasons(matched, resolved)
    assert len(table('wfi-frames.csv'))==16
    assert not any(r['utc'].startswith('2009-05-22')for r in base)
    for rate,score in [(1,6.36),(0,.30),(-1,-.17)]:
        val=next(x for x in table('wfi-controls.csv') if x['group']=='all' and float(x['rate'])==rate)
        known(float(val['score']),score,.005)
    single,=table('tentative.csv')
    assert single['id']=='1026168' and single['id'] not in targets
    known(float(single['diff_from_joint']),.111)
    print('WFI and the 2021 singleton excluded. All numerical checks passed.')

if __name__=='__main__':main()
