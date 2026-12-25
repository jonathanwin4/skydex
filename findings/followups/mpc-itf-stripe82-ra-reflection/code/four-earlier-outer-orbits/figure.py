from pathlib import Path
import pandas as pd,numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
import io
def build(out):
 d=pd.read_csv('stamps.csv')
 m=pd.read_csv('cfimages.csv')
 names=['2014 TK115','2010 PP81','2014 OL394','2010 VE253']
 c=LinearSegmentedColormap.from_list('night',['#101928','#203956','#44799a','#8ecac7','#ffe8a6','#fffbe7'])
 fig=plt.figure(figsize=(11.2,7.4),facecolor='#f7f9fb')
 def tx(x,y,s,sz=11,col='#142b44',b=False,align='left'):
  fig.text(x,y,s,fontsize=sz,color=col,fontweight='bold' if b else 'normal',ha=align,va='center')
 tx(.047,.94,'Four known objects in earlier images',22,b=True)
 tx(.047,.887,'Each image is centred on a position predicted from later observations alone.',12)
 for i,nm in enumerate(names):
  x=.178+.232*i
  tx(x,.807,nm,14,b=True,align='center')
  for j,y in enumerate([.515,.19]):
   w=.175; h=w*11.2/7.4
   a=fig.add_axes([x-w/2,y,w,h]);a.set_axis_off()
   z=d[d.obj==nm] if j==0 else m[m.object==nm.replace(' ','')]
   if len(z):
    img=np.median(z.values[:,2:].astype(float),axis=0)
    size=[19,31][j];img=img.reshape(size,size)
    lim=np.nanmax(img[size//2-2:size//2+3,size//2-2:size//2+3])
    a.imshow(img,origin='lower',cmap=c,vmin=-lim*.42,vmax=lim*1.15,interpolation='nearest')
    for vec in [([.06,.24],[.5,.5]),([.5,.5],[.76,.94])]:
     a.plot(*vec,color='white',alpha=.86,lw=1.1,transform=a.transAxes)
    if j==0:
     lab=f'{len(z)} nights' if len(z)>1 else '1 night · insufficient'
    else:
     lab=f'{len(z)} positions · '+('2003' if i==1 else '2004')
    tx(x,y-.023,lab,11,'#83541a' if (not j and len(z)==1) else '#16324b',False,'center')
   else:
    a.add_patch(mpl.patches.Rectangle((0,0),1,1,color='#e5ebf1'))
    tx(x,y+h/2,'Off detector',12,'#48627a',False,'center')
    tx(x,y-.023,'8 footprint matches',11,'#48627a',False,'center')
 for y,txt in [(.65,'Sloan'),(.32,'CFHT')]:
  fig.text(.055,y,txt,rotation=90,va='center',ha='center',color='#193752',fontsize=14,fontweight='bold')
 tx(.047,.095,'Sloan stacks exclude the discovery tracklet nights. CFHT positions use a local Gaia star calibration.',11)
 tx(.047,.056,'The panels have separate intensity scales and detector orientations. White marks indicate the predicted centre.',10,'#485e70')
 b=io.BytesIO();fig.savefig(b,dpi=140,format='png');plt.close(fig)
 img=Image.open(b).convert('RGB')
 img.save(out,quality=90,method=6)
if __name__=='__main__':build('earlier.webp')
