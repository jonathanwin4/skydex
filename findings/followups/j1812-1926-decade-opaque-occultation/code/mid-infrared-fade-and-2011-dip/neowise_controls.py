import numpy as np;from sig import ph,X,Y,ps,N
RA,DE=273.225194,-19.436696
aw=[l.split('\t') for l in open('dl/aw.tsv')];P=[(-(float(a[0])-RA)*3600*np.cos(np.radians(DE))/ps,(float(a[1])-DE)*3600/ps,float(a[2] or 99),float(a[3] or 99)) for a in aw]
import glob
for d,i in(('wcut',2),('wcut2',3)):
    o=np.load(d+'_out.npy');D=np.load(d+'_D.npy');R=np.load(d+'_R.npy');t=o[:,0];a=t<2016.3;b=(t>=2018)&(t<2021.6);c=t>=2023;f=D[a].mean(0)-D[b].mean(0);r=D[c].mean(0)-D[b].mean(0)
    cal=[];ct=[]
    for x,y,*m in P:
        if max(abs(x),abs(y))>20 or np.hypot(x,y)<2: continue
        k=m[i-2];iso=min([np.hypot(x-q[0],y-q[1]) for q in P if (q[0],q[1])!=(x,y) and q[i]<k+2.5] or [99])
        if k<12.5 and iso>5: cal.append(ph(R,x,y)/10**(-.4*(k-22.5)))
        if k<14: ct.append((k,ph(f,x,y),ph(r,x,y),ph(R,x,y)))
    ct=np.array(ct);sc=np.median(cal);T=(ph(f),ph(r));q=ct[(ct[:,0]>11)];print(d,'my flux/AllWISE',round(sc,2),'n',len(cal));print(' target drop %.0f rise %.0f -> calibrated %.0f %.0f'%(*T,T[0]/sc,T[1]/sc))
    print(' controls on catalogued sources (mag 11-14):',len(q),'drop sd %.0f max %.0f; above target %d'%(1.4826*np.median(abs(q[:,1]-np.median(q[:,1]))),q[:,1].max(),(q[:,1]>T[0]).sum()),'| rise sd %.0f max %.0f above %d'%(1.4826*np.median(abs(q[:,2]-np.median(q[:,2]))),q[:,2].max(),(q[:,2]>T[1]).sum()));print(ct[ct[:,1]>.6*T[0]].round(1).tolist())
    print(' calibration scatter',round(1.4826*np.median(abs(np.array(cal)-sc))/sc,2))
