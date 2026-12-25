import sys;src=open('code/hmove2.py').read().split("rng=np.random")[0];exec(src.replace('print(','(lambda *a,**k:None)('))
# stars at the galaxy distance: red, not proper-motion movers, not saturated neighbours; visually rejected artefacts removed
art={58573,94277,61971,93058,94236,75165,75794,88962,1419,40455,66756,61716,90684,45512}
up=np.maximum(l,0)+3*e;cons=-2.5*np.log10(up/fi)
red=keep&(VI>1.8);ids=lambda m:[i for i in np.where(m)[0] if i not in art and mover(i) is None]
for lo,hi in ((.8,1.5),(1.5,3),(3,8)):
    b=red&(fi>=lo)&(fi<hi);print(f'{lo}-{hi} uJy red n={b.sum()}',{x:len(ids(b&(cons>x))) for x in (1,1.5,2,2.5,3)},'(3-sigma conservative fade > x mag)')
t=np.hypot(*xy.T).argmin();print('target conservative fade %.2f nominal %.2f'%(cons[t],dm[t]));b=red&(fi>=.8)&(cons>1.5);print([(int(i),round(fi[i],2),round(VI[i],1),round(cons[i],2)) for i in ids(b)])
# similar stars: same brightness within factor 1.6 and colour
s=red&(fi>2.11/1.6)&(fi<2.11*1.6)&(VI>2.4);print('close analogues',s.sum(),'dmag 1/50/99 pct',np.round(np.percentile(dm[s],[1,16,50,84,99]),2))
from collections import Counter
print('foreground-looking movers among red 1.3-3.4:',sum(mover(i) is not None for i in np.where(s&(dm>1.5))[0]))
