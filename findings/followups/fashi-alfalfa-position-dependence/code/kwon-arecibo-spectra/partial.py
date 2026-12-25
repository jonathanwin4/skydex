"""Descriptive reclassification of original paired matches by positional agreement."""
from pathlib import Path
from scipy.stats import binomtest
import pandas as pd
import numpy as np

def partition():
    base=Path(__file__).resolve().parent
    a=pd.read_csv(base/'audit_sample.csv')
    d=pd.read_csv(base/'measurements.csv').query('scale==1.5 and status=="ok"')
    m=a.merge(d[['agc','score','min_w','side_complete']],on='agc',how='left')
    x=m[m.Q==0].set_index('pair').join(m[m.Q==-1].set_index('pair'),lsuffix='_c',rsuffix='_t')
    original=(x.score_c>=5)&(x.score_t>=5)
    weak=(x.snr_c<8)&(x.snr_t<8)
    strong=(x.snr_c>=10)&(x.snr_t>=10)
    subsets={'all':x.index.notna(),'score5':original,'score5_weak':original&weak,
             'score5_strong':original&strong,
             'score5_weight80':original&(x.min_w_c>=.8)&(x.min_w_t>=.8),
             'score5_no_optical_spectrum':original&x.desi_targetid_t.isna()&x.sdss_targetid_t.isna(),
             'score5_local5':original&(x.local_c>=5)&(x.local_t>=5),
             'score5_no_DR1':original&x.DR1_relaxed_c.isna()&x.DR1_relaxed_t.isna(),
             'score5_22h_excluded':original&~x.ra_c.between(330,345)&~x.ra_t.between(330,345)}
    records=[]
    for label,selection in subsets.items():
        h=x[selection]
        for gate in [-1,0,5,15]:
            cand=h.sep_c>gate
            control=h.sep_t>gate
            diff=control.astype(int)-cand.astype(int)
            n01=int((diff==1).sum())
            n10=int((diff==-1).sum())
            null=binomtest(n01,n01+n10).pvalue if n01+n10 else 1
            blocks=pd.DataFrame(dict(n=1,d=diff)).groupby((h.ra_c//15).astype(int)).sum()
            idx=np.random.default_rng(7783).integers(len(blocks),size=(20000,len(blocks)))
            lo,hi=np.quantile(blocks.d.values[idx].sum(1)/blocks.n.values[idx].sum(1),[.025,.975])
            records.append(dict(subset=label,sep_gt_arcsec=gate,N=len(h),candidates=cand.sum(),
                          controls=control.sum(),gap=diff.mean(),regions=len(blocks),low=lo,high=hi,
                          only_candidate=n10,only_control=n01,swap_diagnostic=null))
    return pd.DataFrame(records)

if __name__=='__main__':
    p=partition()
    print(p.to_string(index=False))
    p.to_csv(Path(__file__).with_name('partition.csv'),index=False,float_format='%.10g')
