"""Read only the rows around HSC 85058936 from drizzled Hubble products in the public MAST bucket.
Usage: python3 fetch.py PRODUCT_PATH NAME HALF_WIDTH_PIXELS (paths in products.txt)"""
import sys,io,urllib.request,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
RA,DE=334.5835550,40.5467206;H=int(sys.argv[3])
B='https://stpubdata.s3.us-east-1.amazonaws.com/hst/public/'
def rng(u,a,b):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'Range':f'bytes={a}-{b-1}','User-Agent':'research-script'}),timeout=60).read()
def header(u,p):
    b=b''
    while True:
        b+=rng(u,p+len(b),p+len(b)+28800)
        for i in range(0,len(b),2880):
            blk=b[i:i+2880]
            if any(blk[j:j+80].rstrip()==b'END' for j in range(0,2880,80)): return fits.Header.fromstring(b[:i+2880].decode('latin1')),p+i+2880
def go(path,out):
    u=B+path;p=0;h0,p=header(u,0);hs=[fits.PrimaryHDU(header=h0)];cut=None
    for k in range(2):
        h,d=header(u,p);nx,ny=h['NAXIS1'],h['NAXIS2'];bp=abs(h['BITPIX'])//8
        if cut is None:
            w=WCS(h);x,y=[float(v) for v in w.all_world2pix(RA,DE,0)];x0,x1=max(0,int(x)-H),min(nx,int(x)+H);y0,y1=max(0,int(y)-H),min(ny,int(y)+H);cut=1
        a=np.frombuffer(rng(u,d+y0*nx*bp,d+y1*nx*bp),dtype='>f4').reshape(y1-y0,nx)[:,x0:x1]
        h['CRPIX1']-=x0;h['CRPIX2']-=y0;hs.append(fits.ImageHDU(a.astype('f4'),header=h))
        p=d+(nx*ny*bp*h.get('NAXIS3',1)+2879)//2880*2880
    fits.HDUList(hs).writeto(out,overwrite=True,output_verify='silentfix');h=hs[1].header
    print(out,'xy',round(x,1),round(y,1),'shape',hs[1].data.shape,hs[1].header.get('EXTNAME'),hs[2].header.get('EXTNAME'),'unit',h.get('BUNIT'),'exp',h0.get('EXPTIME'),h0.get('DATE-OBS'),'scale',round(abs(h['CD1_1'])*3600 if 'CD1_1' in h else 0,4),'WCS',h.get('WCSNAME'),h0.get('PHOTFLAM',h.get('PHOTFLAM')),h0.get('PHOTPLAM',h.get('PHOTPLAM')))
import os;os.makedirs('dl',exist_ok=True)
go(sys.argv[1],'dl/'+sys.argv[2]+'.fits')
