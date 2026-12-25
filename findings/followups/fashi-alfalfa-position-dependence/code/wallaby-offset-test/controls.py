"""Exploratory field and FAST signal-to-noise matching for two disjoint ASKAP groups."""
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.optimize import linear_sum_assignment

def matched(g,limit=1.25):
    rows=[]
    for field,x in g.groupby('ref_team_release'):
        a=x[x['sample']=='Distinct'].reset_index(drop=True)
        b=x[x['sample']=='Same'].reset_index(drop=True)
        if not len(a) or not len(b): continue
        cost=np.abs(np.log(a.snr.to_numpy()[:,None]/b.snr.to_numpy()[None,:]))
        cost[cost>np.log(limit)]=1e6
        i,j=linear_sum_assignment(cost)
        for k,l in zip(i,j):
            if cost[k,l]>1e5: continue
            u,v=a.iloc[k],b.iloc[l]
            rows.append(dict(field=field,distinct=u.fid,same=v.fid,
                snr_ratio=u.snr/v.snr,
                distinct_change=u.translated-u.r,same_change=v.translated-v.r))
    return pd.DataFrame(rows)

def report(g):
    for limit in [1.10,1.25,1.5]:
        t=matched(g,limit)
        print('SNR ratio limit',limit,'matched',len(t),t.field.value_counts().to_dict())
        print('Change in radius, median by group',t.distinct_change.median(),t.same_change.median())
        print('Closer after translation',int((t.distinct_change<0).sum()),int((t.same_change<0).sum()))
    u=g[g['sample']=='Unpaired']
    for r in [15,20,30,45,60]:
        before=u.r<=r
        after=u.translated<=r
        print(r,'arcsec before',before.sum(),'after',after.sum(),
            'gained',(~before&after).sum(),'lost',(before&~after).sum())

if __name__=='__main__': report(pd.read_csv(Path(__file__).with_name('askap.csv')))
