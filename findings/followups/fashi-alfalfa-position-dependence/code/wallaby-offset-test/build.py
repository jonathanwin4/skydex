"""Rebuild the FASHI position test from public radio and optical catalogs."""
import hashlib
from io import StringIO
import sys
from pathlib import Path
import requests
from scipy.spatial import cKDTree
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RADIO_ONLY='--radio-only' in sys.argv
args=[x for x in sys.argv[1:] if x!='--radio-only']
CACHE = Path(args[0]) if args else HERE / 'cache'

def waves_data(p):
    # Header contains the VizieR server clock. Digest data rows only for Table A1.
    t=p.read_text().split('Opt\tWCS')[1].split('#Table')[0]
    rows=[line.rstrip() for line in t.splitlines() if '\tWCS_' in line]
    assert len(rows)==56
    return '\n'.join(rows).encode()

def waves():
    raw=pd.read_csv(StringIO(waves_data(CACHE/'waves.tsv').decode()),header=None,sep='\t')
    def deg(x):
        a,b,c=x.strip().split()
        return float(a)+float(b)/60+float(c)/3600
    return pd.DataFrame(dict(ra=raw[2].map(deg)*15,dec=raw[4].map(deg),cz=raw[6],name=raw[1]))

def canonical(p):
    if p.name=='waves.tsv':
        return waves_data(p)
    if p.name.startswith(('sdss','desi','wdr')):
        # Archive query services may return the same rows in different orders.
        return b'\n'.join(sorted(p.read_bytes().splitlines()))
    return p.read_bytes()

def retrieve():
    CACHE.mkdir(exist_ok=True)
    for row in pd.read_csv(HERE/'sources.csv').itertuples():
        if RADIO_ONLY and row.file.startswith(('desi','sdss')): continue
        p = CACHE/row.file
        if not p.is_file():
            r = requests.get(row.url, timeout=220)
            r.raise_for_status()
            if r.content.lstrip().startswith(b'<'):
                raise ValueError('Archive returned a service error for '+row.file+'. Retry later or use --radio-only for optical outages.')
            p.write_bytes(r.content)
        payload=canonical(p)
        if hashlib.sha256(payload).hexdigest()!=row.sha256:
            raise ValueError('Input changed. Inspect '+row.file)

def read(key, **kwargs):
    return pd.read_csv(CACHE/key, **kwargs)

def unit(t):
    a,b = np.deg2rad(t.ra),np.deg2rad(t.dec)
    return np.c_[np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)]

def pairs(a,b,r=180,v=100):
    mat=cKDTree(unit(a)).sparse_distance_matrix(
        cKDTree(unit(b)),2*np.sin(np.deg2rad(r/7200)),output_type='coo_matrix')
    dv=b.cz.to_numpy()[mat.col]-a.cz.to_numpy()[mat.row]
    g=pd.DataFrame(dict(i=mat.row,j=mat.col,r=7200*np.rad2deg(np.arcsin(mat.data/2)),v=dv))
    return g[g.v.abs()<=v].sort_values(['r','i','j'])

def unique(g):
    return g[~g.i.duplicated(keep=False)&~g.j.duplicated(keep=False)]

def offset(q,ra,dec):
    q['east']=((q.ra-ra+180)%360-180)*np.cos(np.deg2rad(q.dec))*3600
    q['north']=(q.dec-dec)*3600
    for x,y,s in [(8,-7,'translated'),(8,7,'c1'),(-8,7,'c2'),(-8,-7,'c3')]:
        q[s]=np.hypot(q.east+x,q.north+y)
    q['improve']=q.translated<q.r
    return q

def table(f,b,g):
    q=g.set_index('i').join(f['ra dec cz fid sample agc DR1 snr radec_err clear'.split()])
    for k in ['ra','dec','cz','name','qflag','team_release']:
        if k in b:q['ref_'+k]=q.j.map(b[k])
    return offset(q,q.ref_ra,q.ref_dec)

def summary(q,source,label):
    return dict(source=source,test=label,N=len(q),closer=int(q.improve.sum()),
                le1=int((q.r<=1).sum()),le30=int((q.r<=30).sum()),
                le60=int((q.r<=60).sum()),
                **q['east north r translated c1 c2 c3 snr'.split()].median().to_dict())

def write(t,path):
    t.to_csv(HERE/path,index=False,float_format='%.12g')

def main():
    retrieve()
    a=read('alfalfa.csv').rename(columns={'AGCNr':'agc','RAdeg_HI':'ra','DECdeg_HI':'dec','Vhelio':'cz'})
    f=read('fashi2.csv').rename(columns={'fashi_id':'fid','v_opt':'cz'})
    dr1=read('fashi1.csv',skiprows=[1])
    w=pd.concat([read('wdr1'),read('wdr2')],ignore_index=True)
    w['cz']=299792.458*(1420405751.79/w.freq-1)
    assert len(w)==4165
    w=w.drop_duplicates(['ra','dec','freq'],keep='last').reset_index(drop=True)
    refs=[('ASKAP',w)]
    assert list(map(len,[a,f,dr1,w]))==[31502,156411,41741,2824]
    if not RADIO_ONLY:
        d=pd.concat([read('desi'+k+'.csv') for k in ['0.0','0.02','0.04']],ignore_index=True)
        d=d.rename(columns={'mean_fiber_ra':'ra','mean_fiber_dec':'dec'})
        s=read('sdss_HI_data.csv',comment='#')
        for b in [s,d]: b['cz']=b.z*299792.458
        assert list(map(len,[a,f,dr1,w,d,s]))==[31502,156411,41741,2824,410355,499038]
        refs.extend([('DESI',d),('SDSS',s)])
    h=pairs(a,f,360,300)
    f['clear']=~f.index.isin(h.j)
    m=h[(h.r<=180)&(h.v.abs()<=100)]
    m=m[~m.i.duplicated()&~m.j.duplicated()].set_index('j')
    assert len(m)==28438 and (m.r<1e-6).sum()==9079
    f['sample']=np.where(f.index.isin(m.index),np.where(
        f.index.isin(m[m.r<1e-6].index),'Same','Distinct'),'Unpaired')
    f['agc']=m.i.map(a.agc)
    f['DR1']=f.index.isin(pairs(f,dr1).i)
    train=m.join(f[['ra','dec','sample','snr']])
    train=train[(train.i.map(a.RAdeg_OC)!=0)|(train.i.map(a.DECdeg_OC)!=0)]
    train=offset(train,train.i.map(a.RAdeg_OC),train.i.map(a.DECdeg_OC))
    train['r']=np.hypot(train.east,train.north)
    train['improve']=train.translated<train.r
    rows=[summary(g,'ALFALFA optical',k) for k,g in train.groupby('sample')]
    # Fixed nominal gates in both directions. Re-evaluate uniqueness at the tighter cut.
    cats={}
    for name,cat in refs:
        link=pairs(f,cat)
        t=table(f,cat,unique(link))
        cats[name]=t
        rows += [summary(g,name,k) for k,g in t.groupby('sample')]
        if name=='ASKAP':
            for label,sub in [('strict',unique(link[(link.r<=90)&(link.v.abs()<=50)]))]:
                st=table(f,cat,sub)
                rows += [summary(g,name,label+' '+k) for k,g in st.groupby('sample')]
            write(st.drop(columns='j'),'strict.csv')
            for direction in [-1,1]:
                fake=f.copy()
                fake.ra=(fake.ra+direction*0.25/np.cos(np.deg2rad(fake.dec)))%360
                u=table(fake,cat,unique(pairs(fake,cat)))
                for key,sel in [('all',u),('Unpaired',u[u['sample']=='Unpaired'])]:
                    rows.append(dict(source=name,test=f'shift {direction*15} arcmin {key}',N=len(sel)))
    # Exploratory radio comparison in a separate Arecibo program, WAVES South.
    b=waves()
    t=table(f,b,unique(pairs(f,b)))
    assert not set(t.fid).intersection(cats['ASKAP'].fid)
    rows += [summary(g,'WAVES',k) for k,g in t.groupby('sample')]
    write(t.drop(columns='j'),'waves.csv')
    # Post hoc optical split. These two surveys overlap and were used in FASHI extraction.
    ids=set(pd.read_csv(HERE/'near_optical_ids.csv').fid) if RADIO_ONLY else set()
    for name in ([] if RADIO_ONLY else ['DESI','SDSS']):
        t=cats[name]
        ids.update(t.fid[t.r<=1])
        rows.append(dict(source=name,test='1 to sqrt(2) arcsec',N=((t.r>1)&(t.r<=np.sqrt(2))).sum()))
    for name,t in cats.items():
        t['near_opt']=t.fid.isin(ids)
        q=t[t['sample']=='Unpaired']
        for k,subset in [('clear',q[q.clear]),('near_opt',q[q.near_opt]),('other',q[~q.near_opt]),
                         ('in_DR1',q[q.DR1]),('outside_DR1',q[~q.DR1])]:
            rows.append(summary(subset,name,'Unpaired '+k))
    write(cats['ASKAP'].drop(columns='j'),'askap.csv')
    if RADIO_ONLY:
        optical=pd.read_csv(HERE/'summaries.csv')
        rows.extend(optical[optical.source.isin(['DESI','SDSS'])].to_dict(orient='records'))
        print('Reusing supplied optical summaries and flags.')
    write(pd.DataFrame(rows),'summaries.csv')
    print('Distinct FASHI IDs within 1 arcsec of optical match',len(ids))
    write(pd.DataFrame({'fid':sorted(ids)}),'near_optical_ids.csv')
    radio=cats['ASKAP']
    assert set([224310,225319])<=set(radio.agc)
    print(pd.DataFrame(rows).round(2).to_string(index=False))

if __name__=='__main__': main()
