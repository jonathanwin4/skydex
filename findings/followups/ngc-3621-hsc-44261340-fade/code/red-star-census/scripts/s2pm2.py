import numpy as np,json,re
from matplotlib.path import Path
R,D=169.553735,-32.828286;z=np.load('hst/merged.npz');x0=z['xy'][7141]
L={}
for v in('xk','xl'):
    u=dict(np.load(f'hst/late/f_{v}_08.npz'));p=np.c_[(u['nra']-R)*.84028*3600,(u['nde']-D)*3600]-x0;m=(np.hypot(*p.T)<25)&(u['n23']>.45)&(u['n23']<1.4)&(u['n03']<.5*u['n23']);L[v]=np.c_[p[m],u['n23'][m],u['n03'][m],u['nsh'][m]];print(v,'arrivals within 25":',m.sum())
for a in L['xk']:
    d=np.hypot(*(L['xl'][:,:2]-a[:2]).T);j=d.argmin()
    if d[j]<.08: print('in BOTH visits: r=%.2f" flux %.2f/%.2f 2003 there %.2f'%(np.hypot(*a[:2]),a[2],L['xl'][j,2],a[3]))
# local list of ACS mosaics that contain the star
for x in sorted(json.load(open('hst/svm.json')),key=lambda x:x['t_min'] or 0):
    n=np.array([float(q) for q in re.findall(r'-?\d+\.\d+',x['s_region'] or '')]);n=n[:len(n)//2*2]
    if len(n)>=6 and Path(np.c_[(n[0::2]-169.589918)*.84,n[1::2]+32.850604]).contains_point((0,0)): print(x['obs_id'],x['filters'],round(x['t_min'],1),x['t_exptime'])
