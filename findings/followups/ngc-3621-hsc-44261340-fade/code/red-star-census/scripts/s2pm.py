# did it just move? widen the search to 12" (570 mas/yr) and list same-brightness arrivals and departures
import sys;src=open('code/hmove2.py').read().split("rng=np.random")[0];exec(src.replace('print(','(lambda *a,**k:None)('))
i=7141;T=cKDTree(xy)
for f in sorted(glob.glob('hst/late/f_*_08.npz')):
    u=dict(np.load(f));j=np.hypot((u['nra']-R)*.84028*3600-xy[i,0],(u['nde']-D)*3600-xy[i,1]);base=dict(np.load('hst/base_08.npz'));k=np.hypot((base['ra']-A[i,0])*.84,base['dec']-A[i,1]).argmin()
    if not u['ins'][k]: continue
    print(f[14:16],'MJD %.1f'%u['mjd'],'forced %.3f'%u['f'][k])
    m=(j<12)&(u['n23']>.5)&(u['n23']<1.25)&(u['n03']<.4*u['n23'])
    for a in np.where(m)[0]:
        p=[float(j[a])];pos=np.array([(u['nra'][a]-R)*.84028*3600,(u['nde'][a]-D)*3600]);o=[(int(q),round(float(fi[q]),2)) for q in T.query_ball_point(pos,.6) if .6<fi[q]/u['n23'][a]<1.6 and l[q]<.4*fi[q]]
        print('   arrival r=%.2f" flux %.2f (2003 there %.2f) sharp %.2f own nearby 2003 partner: %s'%(p[0],u['n23'][a],u['n03'][a],u['nsh'][a],o))
