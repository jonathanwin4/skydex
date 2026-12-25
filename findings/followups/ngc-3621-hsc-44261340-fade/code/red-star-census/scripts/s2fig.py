import numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
RA,DE=169.589918,-32.850604;c=np.cos(np.radians(DE));h=2.0;g=np.arange(-h,h+.001,.025);X,Y=np.meshgrid(-g,g)
def cut(o,sh=(0,0),reg=None):
    H=fits.open(f's2/cut/{o}.fits')[0];w=WCS(H.header);x,y=w.all_world2pix(RA+(X+sh[0])/3600/c,DE+(Y+sh[1])/3600,0)
    if reg is not None: x0,y0=w.all_world2pix(RA,DE,0);x+=reg[0]-x0;y+=reg[1]-y0
    return map_coordinates(np.nan_to_num(H.data.astype(float)),[y,x],order=1)
import glob
def stack(b):
    S=[]
    for f in sorted(glob.glob(f's2/reg_*{b}*.npz')):
        q=np.load(f);o=f.split('reg_')[1][:-4]
        if b=='f814w' and ('2780v' in o or '2780z' in o): continue
        S.append(cut(o,reg=q['px'])/q['z'])
    print(b,len(S));return np.median(S,0)
P=[('Dec 1994 to Feb 1995\nHubble, yellow light',stack('f555w')),('Dec 1994 to Jan 1995\nHubble, deep red',stack('f814w')),('Feb 2003\nHubble, deep red',cut('hst_9492_08_acs_wfc_f814w_j8d708')),('Dec 2023\nHubble, deep red',cut('hst_17189_xl_acs_wfc_f814w_jez2xl',(.025,0))),('Jan 2026\nWebb, 5.6 microns',cut('jw07881-o002_t003_miri_f560w',(.162,.004)))]
fig,ax=plt.subplots(1,5,figsize=(12.5,3.1))
for a,(t,I) in zip(ax,P):
    I=I-np.median(I);v=np.percentile(I,99.6);a.imshow(I,origin='lower',cmap='gray',vmin=-.2*v,vmax=v,extent=[-h,h,-h,h]);a.plot([.3,.75],[0,0],c='#ff9d2e',lw=2);a.plot([-.75,-.3],[0,0],c='#ff9d2e',lw=2);a.set_title(t,fontsize=10);a.set_xticks([]);a.set_yticks([])
fig.tight_layout();fig.savefig('second_star.png',dpi=115)
