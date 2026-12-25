import numpy as np,pandas as pd,pathlib
from astropy.io import fits
from scipy.ndimage import map_coordinates
def stamp_name(n,b,c,f):return f'fpC-{n:06d}-{b}{c}-{f:04d}.fit.gz'
def phot(img,x,y):
 # Empirical controls in a 32 x 32 lattice with 12-pixel spacing into frame from target.
 oy,ox=np.indices((32,32));oy=oy.ravel()*12*(1 if y<744 else -1);ox=ox.ravel()*12*(1 if x<1024 else -1)
 X=x+ox;Y=y+oy
 xx,yy=np.meshgrid(np.arange(-9,10),np.arange(-9,10))
 R=(xx-(x-round(x)))**2+(yy-(y-round(y)))**2
 mask=R>6**2
 psf=np.exp(-R/8)
 pw=psf-psf.sum()*mask/mask.sum()
 im=img[np.rint(Y).astype(int)[:,None,None]+yy,np.rint(X).astype(int)[:,None,None]+xx]
 flux=(pw[None,:,:]*im).sum(axis=(1,2))
 scale=1.4826*np.median(np.abs(flux[1:]-np.median(flux[1:])))
 z=(flux-np.median(flux[1:]))/scale
 pix=map_coordinates(im[0].astype(float),[yy+9+y-round(y),xx+9+x-round(x)],order=1,mode='nearest')
 img0=(pix-np.median(pix[mask]))/(scale/np.sqrt((pw**2).sum()))
 return z,img0
