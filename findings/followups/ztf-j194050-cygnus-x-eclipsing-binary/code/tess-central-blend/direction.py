"""Standalone TESSCut direction check for kernl's ZTF J194050.27+321351.7.
NASA TESS via MAST TESSCut. Comparison position from ESA Gaia DR4.
Dependencies: Python 3.12, numpy, scipy, pandas, astropy (raw FITS only).
Run with --download to obtain public data, or place 7 unzipped TESSCut
15x15 files in the input folder. Use --verify to check supplied tables.
"""
import argparse
from pathlib import Path
from zipfile import ZipFile
import io, os, urllib.request, hashlib

os.environ.update(OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1")
import numpy as np
import pandas as pd
from scipy.ndimage import median_filter

DIR = Path(__file__).resolve().parent
TARGET = np.array([295.2094421386719, 32.23102951049805])
# Gaia DR4 2033344754670304000 at epoch 2017.5, degrees and mas/yr.
NEIGHBOR = np.array([295.20821749180743, 32.227740746961324])
PM = np.array([3.1799331544922715, -2.2617499479120644])
DETECTORS = {14:'1-2',40:'1-1',41:'1-2',54:'2-1',74:'4-4',75:'4-3',81:'2-1'}

def public_data(folder, sector, download):
    from astropy.io import fits
    prefix = f'tess-s{sector:04d}-{DETECTORS[sector]}_'
    fname = prefix + '295.209442_32.231030_15x15_astrocut.fits'
    path = folder / fname
    if not path.exists() and download:
        url = ('https://mast.stsci.edu/tesscut/api/v0.1/astrocut?'
               f'ra={TARGET[0]}&dec={TARGET[1]}&sector={sector}&x=15&y=15&units=px')
        with urllib.request.urlopen(url,timeout=180) as request:
            with ZipFile(io.BytesIO(request.read())) as archive:
                matches = [p for p in archive.namelist() if Path(p).name.startswith(prefix)
                           and p.endswith('_15x15_astrocut.fits')]
                if len(matches) != 1:
                    raise ValueError(f'Expected one matching detector, found {matches}')
                path.write_bytes(archive.read(matches[0]))
    with fits.open(path,memmap=False) as h:
        pix = h[1].data
        hdr = h['APERTURE'].header
        mask = ((pix['QUALITY']==0) & np.isfinite(pix['TIME'])
                & np.isfinite(pix['FLUX']).all(axis=(1,2)))
        return dict(original=pix['TIME'][mask].astype(float),
                    f=pix['FLUX'][mask].astype(np.float32),
                    header=hdr.tostring(sep='',padding=False))

def numeric_hash(d):
    h = hashlib.sha256()
    for a in (np.asarray(d['original'],dtype='<f8'), np.asarray(d['f'],dtype='<f4')):
        h.update(a.tobytes())
    return h.hexdigest()

def mad(x,axis=0):
    return np.median(abs(x-np.median(x,axis=axis,keepdims=True)),axis=axis)*1.4826

sectors=[14,40,41,54,74,75,81]
epoch,period=58217.9784494903,1.5579149314953187
def difference(t,t0=epoch,p=period):
    return (t-t0+p/2)%p-p/2

def geometry(d):
    # Local linear plate from original FITS header, no fitted parent locations.
    s=str(d["header"])
    h={s[i:i+8].strip():s[i+10:i+80].split('/')[0] for i in range(0,len(s),80)}
    M=np.array([[float(h[f"PC{i}_{j}"])*float(h[f"CDELT{i}"]) for j in (1,2)]
                for i in (1,2)])*3600
    origin=np.array([float(h["CRPIX1"]),float(h["CRPIX2"])])-1
    coords=np.array([float(h["CRVAL1"]),float(h["CRVAL2"])])
    def xy(positions):
        delta=(positions-coords)*[np.cos(np.radians(coords[1]))*3600,3600]
        return origin+delta@np.linalg.inv(M).T
    return xy,M

def extract(d,center):
    y,x=np.mgrid[:15,:15]
    r=np.hypot(x-center[0],y-center[1])
    pick=(r<2.85)
    pos=np.column_stack([x[pick],y[pick]])
    f=d["f"].astype(float)
    back=f[:,r>3.6]
    sky=np.median(back,axis=1)
    back-=sky[:,None]
    back=(back-np.median(back,axis=0))/np.maximum(.01,mad(back))
    # Background and pointing model trained on exterior pixels without ephemeris.
    g=np.clip(back,-6,6)
    pc=g@np.linalg.eigh(g.T@g)[1][:,-10:][:,::-1]
    scale=max(mad(sky),.1)
    ok=(np.abs(sky-np.median(sky))<12*scale)&(np.median(np.abs(back),axis=1)<5)
    X=f[:,pick]-sky[:,None]
    base=np.column_stack([np.ones(len(f)),sky,pc])
    return pos,ok,X,base

def clean(t,ok,X,base,n):
    # Regression on exterior principal components and 0.6 day running baseline.
    predictors=base[ok,:2+n]
    raw=X[ok]
    resid=raw-predictors@np.linalg.lstsq(predictors,raw,rcond=None)[0]
    k=2*round(.30/np.median(np.diff(t)))+1
    # Decimate the sliding median for fine cadence, with linear interpolation.
    stride=max(1,k//40)
    k2=2*(k//(2*stride))+1
    sample=median_filter(resid[::stride],size=(k2,1),mode='nearest')
    idx=np.arange(len(resid))
    trend=np.column_stack([np.interp(idx,idx[::stride],col) for col in sample.T])
    Y=trend-resid
    noise=np.maximum(.01,mad(Y))
    Z=np.clip(Y/noise,-6,6)
    return Z,noise

def profile(pos,xy,sigma):
    return np.exp(-.5*np.sum(((pos-xy)/sigma)**2,axis=1))
def project(pos,target,bright,width,noise):
    # Remove spatial constant + gradient from every whitened contrast.
    plane=np.column_stack([np.ones(len(pos)),pos])/noise[:,None]
    Q=np.eye(len(pos))-plane@np.linalg.pinv(plane)
    def unit(loc):
        v=Q@(profile(pos,loc,width)/noise)
        return v/np.linalg.norm(v)
    return np.stack([unit(target),unit(bright)],axis=1)
def kernel(t,shift=0,clock='main'):
    def weights(dt):
        return np.exp(-.5*(dt/.031)**2)-.031/.13*np.exp(-.5*(dt/.13)**2)
    if clock=='frozen':
        dt=difference(t,58217.979183434654,1.5579156655763706)
    else:
        dt=difference(t)
    v=weights((dt-shift*period+period/2)%period-period/2)
    v-=np.mean(v)
    return v/np.linalg.norm(v)


def analyze(load, output):
    rows, stamps, visits = [], [], []
    for s in sectors:
        d = load(s)
        xy,M = geometry(d)
        # Approximate heliocentric UTC. The +/- 3 min checks stress this choice.
        t = d['original'] + 56999.5 - .0008
        cen = xy(TARGET)
        year = (np.mean(t) - 57936.5) / 365.25
        other = xy(NEIGHBOR + PM * year / [3.6e6*np.cos(np.radians(NEIGHBOR[1])),3.6e6])
        direction = (other-cen)/np.linalg.norm(other-cen)
        pos,mask,X,base = extract(d,cen)
        stamps.append([s,len(t),mask.sum(),*cen,*other,numeric_hash(d)])
        for n in [6,2,10]:
            Z,noise = clean(t,mask,X,base,n)
            tt = t[mask]
            configs = [('main',0,0,.65,tt)]
            if n==6:
                configs += [('broad',0,0,.85,tt),('narrow',0,0,.50,tt),
                            ('frozen',0,0,.65,tt),
                            ('early_3min',0,0,.65,tt-3/1440),
                            ('late_3min',0,0,.65,tt+3/1440)]
                for step in np.arange(.05,.501,.05):
                    configs.append((f'offset_{step:.2f}',0,step,.65,tt))
                configs.extend([('phase',k/60,0,.65,tt) for k in range(6,55)])
            for name,phase,step,width,stamp in configs:
                mat=project(pos,cen-step*direction,other-step*direction,width,noise)
                v=kernel(stamp,phase,name)
                projections = Z @ mat
                a,b = v @ projections
                diff=max(a,0)**2-max(b,0)**2
                rows.append([s,len(tt),n,name,phase,a,b,diff])
                if name=='main' and n==6:
                    cycle=np.rint((stamp-epoch)/period).astype(int)
                    for i in np.unique(cycle):
                        m=cycle==i
                        pair=v[m]@projections[m]
                        visits.append([s,i,epoch+i*period,m.sum(),
                                       np.sum(abs(stamp[m]-epoch-i*period)<.03895),*pair])
    output.mkdir(parents=True,exist_ok=True)
    data=pd.DataFrame(rows,columns=['sector','cadences','components','test','phase','ztf','bright','contrast'])
    prod=pd.DataFrame(stamps,columns=['sector','quality_zero','selected','xt','yt','xb','yb','sha256'])
    evt=pd.DataFrame(visits,columns=['sector','cycle','hmjd_approx','samples','central_samples','ztf','bright'])
    for name,table in [('scores',data),('products',prod),('contributions',evt)]:
        table.to_csv(output/(name+'.csv'),index=False,float_format='%.12g')
    summarize(data,evt)

def summarize(data,evt):
    main=data[(data.test=='main')&(data.components==6)].sort_values('sector')
    assert main.sector.tolist()==sectors
    calc=data.ztf.clip(lower=0)**2-data.bright.clip(lower=0)**2
    assert np.allclose(calc,data.contrast,rtol=1e-7,atol=1e-7)
    totals=evt.groupby('sector')[['ztf','bright']].sum()
    assert np.allclose(totals.values,main[['ztf','bright']].values,atol=1e-7)
    controls=data[data.test=='phase'].groupby('phase').contrast.sum()
    print(main.round(4).to_string(index=False))
    print(data[data.test!='phase'].groupby(['components','test']).contrast.agg(
        combined='sum',positive=lambda x:sum(x>0)).round(4))
    print('Selected cadences',main.cadences.sum())
    print('Phase controls',len(controls),'maximum',controls.max())
    print('Smallest combined contrast dropping one sector',main.contrast.sum()-main.contrast.max())

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=DIR/'tesscut')
    parser.add_argument('--output',type=Path,default=DIR/'recomputed')
    parser.add_argument('--download',action='store_true')
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    if args.verify:
        summarize(pd.read_csv(DIR/'scores.csv'),pd.read_csv(DIR/'contributions.csv'))
    else:
        args.input.mkdir(parents=True,exist_ok=True)
        analyze(lambda s:public_data(args.input,s,args.download),args.output)
