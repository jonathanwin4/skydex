"""Check angular separations using an independent spherical implementation and draw the figure."""
from pathlib import Path
from controls import report as controlled
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter

HERE=Path(__file__).resolve().parent

def check(filename):
    g=pd.read_csv(HERE/filename)
    first=SkyCoord(g.ra.values,g.dec.values,unit='deg')
    ref=SkyCoord(g.ref_ra.values,g.ref_dec.values,unit='deg')
    sep=ref.separation(first).arcsec
    east,north=ref.spherical_offsets_to(first)
    shifted=first.spherical_offsets_by(8*east.unit/3600,-7*north.unit/3600)
    moved=ref.separation(shifted).arcsec
    # Main analysis uses east/north tangent offsets at the FASHI position.
    assert np.allclose(sep,g.r,atol=1e-4)
    assert np.max(abs(g.east-east.arcsec))<0.05
    assert np.max(abs(g.north-north.arcsec))<0.05
    assert np.max(abs(moved-g.translated))<0.05
    assert np.array_equal(moved<sep,g.improve)
    assert np.max(abs(g.ref_cz-g.cz-g.v))<1e-5
    assert g.fid.is_unique
    ids=pd.read_csv(HERE/'near_optical_ids.csv').fid
    if 'near_opt' in g: assert np.array_equal(g.fid.isin(ids),g.near_opt)
    assert len(ids)==14585 and ids.is_unique
    return g

def report(g,tag):
    print(f'{tag:28}  {g.improve.sum():3}/{len(g):3} closer  '
          f'E {g.east.median():6.2f}  N {g.north.median():6.2f}  '
          f'separation {g.r.median():5.2f} -> {g.translated.median():5.2f}')

def audit():
    g=check('askap.csv')
    h=check('strict.csv')
    assert g.ref_name.is_unique
    assert len(g)==401 and set([224310,225319])<=set(g.agc)
    s=pd.read_csv(HERE/'summaries.csv')
    for group in ['Distinct','Same','Unpaired']:
        for a,tag in [(g,''),(h,'strict ')]:
            z=a[a['sample']==group]
            t=s[(s.source=='ASKAP')&(s.test==tag+group)].iloc[0]
            assert t.N==len(z) and t.closer==z.improve.sum()
            for col in ['east','north','r','translated','c1','c2','c3']:
                assert abs(z[col].median()-t[col])<1e-5
            report(z,tag+group)
    u=g[g['sample']=='Unpaired']
    assert (len(u),u.improve.sum())==(179,125)
    for k,t in u.groupby('ref_team_release'):
        report(t,k)
        report(u[u.ref_team_release!=k],'omit '+k)
    report(u[u.clear],'No broader Arecibo match')
    report(u[~u.near_opt],'No close optical association')
    report(u[u.ref_qflag==0],'WALLABY qflag 0')
    assert not u[u.near_opt].improve.any()
    for cat in ['DESI','SDSS']:
        t=s[(s.source==cat)&(s.test.isin(['Distinct','Same','Unpaired']))]
        print(cat,'optical rows',int(t.N.sum()),'within one arcsec',int(t.le1.sum()))
    print('Reference check based on fixed existing associations, no rematching.')
    waves=check('waves.csv')
    assert not set(waves.fid).intersection(g.fid)
    for key,t in waves.groupby('sample'):
        report(t,'WAVES South '+key)
    controlled(g)
    return g

def draw(g):
    fig=plt.figure(figsize=(11.6,5.9), facecolor='white')
    ink='#142e4a'; muted='#465f76'; lines='#d7e0e7'; red='#b34530'; green='#00786b'
    fig.text(.053,.91,'A position shift helps one group and hurts another',size=19,weight='bold',color=ink)
    fig.text(.053,.85,'Fixed trial for FASHI DR2   •   8″ east and 7″ south   •   Reference positions from ASKAP',size=12,color=muted)
    groups=[('Unpaired','No ALFALFA pair'),('Distinct','Different positions'),('Same','Identical positions')]
    for i,(group,label) in enumerate(groups):
        t=g[g['sample']==group]
        ax=fig.add_axes([.073+i*.313,.26,.265,.44])
        for name,c in [('r',ink),('translated',green)]:
            vals=np.sort(t[name].values)
            ax.step(np.r_[0,vals],np.arange(len(vals)+1)/len(vals),where='post',color=c,lw=2.0)
            ax.scatter([np.median(vals)],[.50],color=c,s=36,zorder=4,edgecolor='white',lw=.7)
        ax.set_axisbelow(True)
        ax.axhline(.5,c='#a8b9c7',ls='--',lw=1)
        ax.set(xlim=(0,80),ylim=(0,1),xticks=[0,20,40,60,80],yticks=[0,.25,.5,.75,1])
        ax.grid(axis='y',color=lines,linewidth=.7)
        ax.spines[:].set_visible(False)
        ax.tick_params(axis='both',length=0,labelsize=10,colors=muted,pad=5)
        if not i: ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
        else: ax.set_yticklabels([])
        ax.set_title(f'{label}  (n={len(t)})',weight='bold',size=11,color=ink,pad=20)
        col=red if t.translated.median()>t.r.median() else green
        ax.text(.5,-.255,f'Median    {t.r.median():.1f}″ → {t.translated.median():.1f}″',
                transform=ax.transAxes,ha='center',fontsize=12,weight='bold',color=col)
    fig.text(.06,.055,'Share of sources within each distance of ASKAP (arcsec)',size=11,color=muted)
    fig.text(.655,.055,'━  Published',size=11,color=ink,weight='bold')
    fig.text(.803,.055,'━  Shifted',size=11,color=green,weight='bold')
    fig.savefig(HERE/'offsets.png',dpi=145)
    plt.close(fig)

if __name__=='__main__': draw(audit())
