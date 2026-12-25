import re;s=open('code/hstamps.py').read()
s=s[:s.index('n=len(S);nc=7')]
exec(s)
W=[(26867,'Our star'),(7141,'Second vanished star'),(15650,'Faint red fader'),(72433,'Faint red fader'),(16600,'SN 2024ggi star')]
fig,ax=plt.subplots(2,5,figsize=(11,4.9),facecolor='w')
for k,(i,t) in enumerate(W):
    b='08' if A[i,10]==8 else '07';j=np.where((base[b]['ra']==A[i,0])&(base[b]['dec']==A[i,1]))[0][0];best=None
    for f in glob.glob(f'hst/late/f_*_{b}.npz'):
        v=f.split('f_')[1].split('_')[0];q=np.load(f)
        if v!='xh' and q['ins'][j] and (best is None or q['sd']<best[1]): best=(v,q['sd'],q['px'][j],q['py'][j],q['zp'],float(q['mjd']))
    print(i,t,best[0],best[5]);a=cut(bi[b],base[b]['x'][j],base[b]['y'][j]);c=cut(fits.getdata(f'hst/late/{best[0]}.fits',memmap=True),best[2],best[3])/best[4];vm=.2 if A[i,2]>1.2 else .12
    for r,q in enumerate((a,c)):
        x=ax[r,k];x.imshow(q-np.median(q),origin='lower',cmap='gray',vmin=-.15*vm,vmax=vm,extent=[-1.3,1.3]*2);x.plot([.2,.5],[0,0],c='#ff9d2e',lw=2);x.plot([-.5,-.2],[0,0],c='#ff9d2e',lw=2);x.set_xticks([]);x.set_yticks([])
    ax[0,k].set_title(t,fontsize=10)
ax[0,0].set_ylabel('February 2003',fontsize=10);ax[1,0].set_ylabel('December 2023',fontsize=10);fig.tight_layout();fig.savefig('red_star_faders.png',dpi=110)
