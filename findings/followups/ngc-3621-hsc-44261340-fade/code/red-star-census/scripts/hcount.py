# search completeness and the reverse search (stars that appeared or brightened)
import sys;src=open('code/hmove2.py').read().split("rng=np.random")[0];exec(src.replace('print(','(lambda *a,**k:None)('))
rng=np.random.default_rng(1)
red=keep&(VI>1.8)
for lo,hi in ((1,2),(2,4),(4,12)):
    m=red&(fi>lo)&(fi<hi);print(f'red stars {lo}-{hi} uJy: {m.sum()}, with >=2 later visits {(m&(A[:,6]>1)).sum()}; median later 3-sigma limit {np.median(3*e[m]):.3f} uJy = fade up to {2.5*np.log10(np.median(fi[m])/np.median(3*e[m])):.1f} mag measurable')
c=np.where(keep&(fi>.8)&(fi<20)&(dm>1.5))[0];mv={i:mover(i) for i in c}
for nm,f in (('red',VI>1.8),('other',VI<=1.8)):
    q=[i for i in c if f[i] and mv[i]];print(nm,'faders>1.5 mag explained as moved:',len(q),'; flux 0.8-4:',sum(fi[i]<4 for i in q),'; displacement" ',np.round(sorted(mv[i][0] for i in q),2))
    print('   small/uncertain (0.8-4uJy):',[(int(i),round(fi[i],2),round(VI[i],1),round(dm[i],1),round(mv[i][0],2),round(mv[i][1],2)) for i in q if fi[i]<4])
# risers: late sources of >1 uJy with <25% in 2003 and no vanished 2003 partner of same flux within 2.6"
R_=[]
for B in (7,8):
    M=L[B];g=np.where((M[:,3]>1)&(M[:,3]<20)&(M[:,2]<.25*M[:,3]))[0]
    for j in g:
        p=[ix[B][k] for k in TB[B].query_ball_point(M[j,:2],2.6)];p=[i for i in p if .7*M[j,3]<fi[i]<1.4*M[j,3] and l[i]<.5*fi[i]]
        n=len([k for k in TL[B].query_ball_point(M[j,:2],.06) if M[k,3]>.5*M[j,3]])
        if not p: R_.append((*M[j,:2],M[j,2],M[j,3],M[j,4],n))
R_=np.array(R_);print('risers raw',len(R_),'seen in >=2 visits',(R_[:,5]>1).sum());o=R_[R_[:,5]>1];o=o[np.argsort(-o[:,3])]
s=[]
for r in o:
    if all(np.hypot(*(r[:2]-q[:2]))>.1 for q in s): s.append(r)
for r in s[:25]: print('riser E%.1f N%.1f 2003 %.3f late %.2f sharp %.2f nv %d'%tuple(r))
