"""Recheck the supplied derived measurements offline. Python 3 with NumPy."""
import csv
from pathlib import Path
from statistics import median
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ztf


def rows(name):
    return ztf.read(ztf.HERE / (name + '.csv'))


def verify():
    folded, tests = ztf.check(rows('ztf_relative'))
    for computed, name in [(folded,'ztf_fold'), (tests,'ztf_tests')]:
        stored = rows(name)
        assert len(computed)==len(stored)
        for a,b in zip(computed,stored):
            assert a['band']==b['band']
            assert all(abs(float(a[k])-float(b[k]))<1e-7 for k in b if k!='band')

    events = rows('tess_events')
    sectors = rows('tess_sectors')
    assert len(set(s['sector'] for s in sectors))==13
    assert len(set((e['sector'],e['cycle'],e['shift']) for e in events))==len(events)
    for shift, pre in [(0,''),(.25,'control_')]:
        count = 0
        pos = 0
        for s in sectors:
            sub = [float(e['depth']) for e in events if e['sector']==s['sector'] and float(e['shift'])==shift]
            positives = sum(x>0 for x in sub)
            assert len(sub)==int(s[pre+'cycles'])
            assert positives==int(s[pre+'positive'])
            assert abs(median(sub)-float(s[pre+'median']))<.00001
            if not shift:
                assert median(sub)>0
            count += len(sub)
            pos += positives
        print('TESS shift and positive deficits / total',shift,pos,count)

    visits = {r['visit']:r for r in rows('gaia_visits')}
    pairs = rows('gaia_pairs')
    assert len({p[k] for p in pairs for k in ['visit1','visit2']})==2*len(pairs)
    dips, controls = [], []
    for p in pairs:
        a,b = [visits[p[k]] for k in ['visit1','visit2']]
        assert 100 < (float(b['t'])-float(a['t']))*1440 < 110
        assert abs(float(p['angle_difference_deg']))<.5
        if p['group']=='dip1':
            a,b=b,a
        delta = float(b['ratio'])-float(a['ratio'])
        assert abs(delta-float(p['delta_ratio']))<1e-9
        if p['group'].startswith('dip'):
            assert abs(float(b['phase']))<.05 and abs(float(a['phase']))>=.12
            dips.append(delta)
        if p['group']=='control':
            assert min(abs(float(v['phase'])) for v in (a,b))>=.12
            controls.append(abs(delta))
    assert len(dips)==8 and len(controls)==7 and max(dips)<-max(controls)
    print('Gaia dip pairs, range, median',len(dips),min(dips),max(dips),median(dips))
    print('Gaia outside pairs, largest absolute difference',len(controls),max(controls))
    print('All table comparisons passed.')


if __name__ == '__main__':
    verify()
