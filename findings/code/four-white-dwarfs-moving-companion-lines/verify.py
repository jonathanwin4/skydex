#!/usr/bin/env python3
"""Recomputes the quoted numbers from the tables in this folder. Standard library only, under a minute.
1 clock errors  2 companion's swing from calcium, all data, SDSS alone, DESI alone  3 companion's swing from single hydrogen speeds
4 white dwarf's swing from single speeds  5 glow on the lit and the dark side  6 companion masses  7 random clocks (TRIALS=1000 is faster)  8 lines planted at known speeds  9 controls"""
import csv,math,os,random
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda f:list(csv.DictReader(open(os.path.join(H,f)))); TAU=2*math.pi; WIDTH=50.
S={r['star']:r for r in rd('stars.csv')}; X={r['id']:r for r in rd('exposures.csv')}; F=lambda s,k:float(S[s][k])
for x in X.values():
    s=x['star']; f,T=F(s,'ztf_cycles_per_day'),F(s,'time_of_maximum_mjd_tdb'); t=float(x['mid_time_mjd_tdb']); x['lap']=((t-T)*f)%1; x['elap']=math.hypot((t-T)*F(s,'error'),F(s,'error_days')*f); x['dx']=float(x['minutes'])/1440*f
print('1. Period and clock error, in laps')
for s in S:
    f=F(s,'ztf_cycles_per_day'); y={}
    for x in X.values():
        if x['star']==s: a=int(2000+(float(x['mid_time_mjd_tdb'])-51544)/365.25); y[a]=max(y.get(a,0),x['elap'])
    print('   %-11s %.7f +- %.7f d = %.4f h;'%(s,1/f,F(s,'error')/f/f,24/f),', '.join('%d %.3f'%(a,b) for a,b in sorted(y.items())))
STEP=10; VG=list(range(-600,601,STEP)); TOP=len(VG)-1.001; BAND=31; dot=lambda a,b:sum(p*q for p,q in zip(a,b))
def basis(v,s):
    B=[]
    for k in range(5):
        c=[(a/1300)**k*w for a,w in zip(v,s)]
        for _ in (0,1):
            for b in B: d=dot(b,c); c=[p-d*q for p,q in zip(c,b)]
        n=math.sqrt(dot(c,c)); B.append([p/n for p in c])
    return B
def clean(c,B):
    for b in B: d=dot(b,c); c=[p-d*q for p,q in zip(c,b)]
    return c
win={}
for r in rd('calcium.csv'): win.setdefault((r['id'],r['line_angstrom']),[]).append((float(r['velocity_kms']),float(r['flux']),1/float(r['error'])))
ROWS=[]; dropped=0
def row(x,l,q):
    v,y,s=zip(*q); r=clean([a*b for a,b in zip(y,s)],basis(v,s)); k=[j for j in range(len(v)) if abs(r[j])<9]     # only wild points go; a tighter cut could remove the peak of a companion's line
    v,y,s=[[a[j] for j in k] for a in (v,y,s)]; B=basis(v,s); r=clean([a*b for a,b in zip(y,s)],B); g=math.sqrt(max(1,dot(r,r)/(len(r)-5))); r=[a/g for a in r]; w=math.hypot(WIDTH,float(x['sigma_inst_calcium_kms'])); G=[clean([math.exp(-.5*((a-vc)/w)**2)*b/g for a,b in zip(v,s)],B) for vc in VG]
    return (x,l,[dot(a,r) for a in G],[[dot(G[i],G[i+d]) for d in range(min(BAND,len(G)-i))]+[0]*(BAND-len(G)+i) for i in range(len(G))]),len(q)-len(v)
for (i,l),q in win.items(): z,d=row(X[i],l,q); ROWS.append(z); dropped+=d
def over(N,u,p):
    """squared length of the smeared line: all pairs of its three parts at the grid places u with weights p"""
    h=0
    for i in range(3):
        h+=p[i]**2*N[int(u[i]+.5)][0]
        for j in range(i): lo=min(u[i],u[j]); d=abs(u[i]-u[j]); k=int(d); z=d-k; n=N[int(lo+.5)]; h+=2*p[i]*p[j]*(n[k]*(1-z)+n[k+1]*z) if k<BAND-1 else 0
    return h
def table(R,Ks,gs):
    """chi-square gained by lines at velocity g - K sin(lap), smeared over the exposure, strength following the lit part of the companion, one strength per line"""
    Z={}; P=[(l,A,N,[math.sin(TAU*(x['lap']+q*x['dx'])) for q in (-1/3,0,1/3)],[(1+math.cos(TAU*(x['lap']+q*x['dx'])))/6 for q in (-1/3,0,1/3)]) for x,l,A,N in R]
    for K in Ks:
        for g in gs:
            n={};h={}
            for l,A,N,s,w in P:
                u=[min(max((g-K*a+600)/STEP,0),TOP) for a in s]; n[l]=n.get(l,0)+sum(b*(A[int(a)]*(1-a%1)+A[int(a)+1]*(a%1)) for a,b in zip(u,w)); h[l]=h.get(l,0)+over(N,u,w)
            Z[K,g]=sum(n[l]**2/h[l] for l in n if n[l]>0 and h[l]>0)
    return Z
def orbit(R):
    Z=table(R,list(range(100,341,5))+[0]+list(range(-340,-99,40)),range(-150,151,10)); up={k:v for k,v in Z.items() if k[0]>0}; m=max(up.values()); K,g=max(up,key=up.get); ok=[a for (a,_),v in up.items() if v>m-1]; return K,min(ok),max(ok),g,m,max(v for (a,_),v in Z.items() if a==0),max(v for (a,_),v in Z.items() if a<0)
print('2. Heated side, calcium alone (steps of 5 km/s; %d of %d points dropped)'%(dropped,sum(len(q) for q in win.values()))); CA={}
for s in S:
    for who in ('all','SDSS','DESI'):
        R=[r for r in ROWS if r[0]['star']==s and who in ('all',r[0]['instrument'])]; n=len({r[0]['id'] for r in R})
        if n<2: continue
        o=orbit(R); CA[s,who]=o; print('   %-11s %-4s %2d spectra: half swing %d [%d, %d], mean %d; chi-square gain %.0f, line at rest %.0f, reversed %.0f'%((s,who,n)+o))
def line(q):
    a=sum(w for _,_,w in q); b=sum(w*z for z,_,w in q); c=sum(w*z*z for z,_,w in q); y=sum(w*v for _,v,w in q); u=sum(w*v*z for z,v,w in q); D=a*c-b*b; m=(c*y-b*u)/D; k=(a*u-b*y)/D; x2=sum(w*(v-m-k*z)**2 for z,v,w in q); return k,math.sqrt(a/D*max(1,x2/max(1,len(q)-2))),m,x2,sum(w*(v-y/a)**2 for z,v,w in q)
print('3. Heated side, single hydrogen speeds with a gain of 9 or more')
for s in S:
    for who in ('all','SDSS','DESI'):
        q=[(-math.sin(TAU*x['lap']),float(x['halpha_kms']),1/(max(8,(float(x['halpha_high'])-float(x['halpha_low']))/2)**2+(TAU*x['elap']*math.cos(TAU*x['lap'])*220)**2)) for x in X.values() if x['star']==s and float(x['halpha_gain_chi2'])>=9 and not x['note'] and who in ('all',x['instrument'])]
        if len(q)>2: k=line(q); print('   %-11s %-4s %2d spectra: %.0f +- %.0f, mean %.0f; chi-square %.0f, constant speed %.0f'%((s,who,len(q))+k))
print('4. White dwarf, single speeds from H beta to H delta')
for s in S:
    q=[(math.sin(TAU*x['lap']),float(x['white_dwarf_kms']),1/float(x['white_dwarf_error'])**2) for x in X.values() if x['star']==s and x['white_dwarf_kms']]; k=line(q); print('   %-11s %d spectra: %+.0f +- %.0f, opposite to the heated side; chi-square %.0f, without motion %.0f; adopted from the joint fits %s +- %s'%(s,len(q),k[0],k[1],k[3],k[4],S[s]['white_dwarf_swing_kms_joint_fit'],S[s]['white_dwarf_swing_error']))
print('5. Hydrogen glow in Angstrom: within 0.2 laps of maximum light / within 0.1 laps of minimum')
for s in S:
    o=[]
    for lit in (True,False):
        q=[(float(x['halpha_strength_A']),1/float(x['halpha_strength_error'])**2) for x in X.values() if x['star']==s and (abs((x['lap']+.5)%1-.5)<.2 if lit else abs(x['lap']-.5)<.1)]
        o.append('%.2f +- %.2f'%(sum(a*w for a,w in q)/sum(w for _,w in q),sum(w for _,w in q)**-.5) if q else 'no spectrum')
    print('   %-11s %s / %s'%(s,*o))
print('6. Companion masses in suns: median, 68% and 95% range, share of draws below 0.075'); random.seed(1)
rad=lambda m:.10 if m<.08 else .10+(m-.08) if m<.1 else .02+m
for s in S:
    for c,e in (('helium_core','he'),('carbon_oxygen','co')):
        if not S[s]['white_dwarf_mass_'+c]: continue
        M=[]; P=1/F(s,'ztf_cycles_per_day')/365.25
        for _ in range(12000):
            m1=random.gauss(F(s,'white_dwarf_mass_'+c),F(s,'error_'+e)); ke=random.gauss(F(s,'heated_side_swing_kms'),F(s,'heated_side_swing_error')); k1=random.gauss(F(s,'white_dwarf_swing_kms_joint_fit'),F(s,'white_dwarf_swing_error')); f=random.random(); z=random.uniform(.9,1.25)
            if k1<=0: continue
            q=k1/ke
            for _ in range(12): a=(m1*(1+q)*P*P)**(1/3)*215.03; k2=ke/max(.4,1-f*z*rad(q*m1)*(1+q)/a); q=k1/k2
            if 1.0361e-7*k2**3*P*365.25*(1+q)**2/m1<=1: M.append(q*m1)
        M.sort(); g=lambda u:M[int(u*len(M))]; print('   %-11s white dwarf %s (%s): %.3f, %.3f to %.3f, %.3f to %.3f, %.0f%%'%(s,S[s]['white_dwarf_mass_'+c],c.replace('_',' '),g(.5),g(.16),g(.84),g(.025),g(.975),100*sum(a<.075 for a in M)/len(M)))
print('7. Calcium with a random start of the lap in every observing run: how many clocks fit as well as the one from ZTF'); random.seed(2); T=int(os.environ.get('TRIALS','20000')); NP=50; KG=[(K,g) for K in range(100,341,20) for g in range(-150,151,15)]
def cells(A,N,x,off):
    p=[x['lap']+off+q*x['dx'] for q in (-1/3,0,1/3)]; s=[math.sin(TAU*a) for a in p]; w=[(1+math.cos(TAU*a))/6 for a in p]; n=[];h=[]
    for K,g in KG: u=[min(max((g-K*a+600)/STEP,0),TOP) for a in s]; n.append(sum(b*(A[int(a)]*(1-a%1)+A[int(a)+1]*(a%1)) for a,b in zip(u,w))); h.append(over(N,u,w))
    return n,h
for s in S:
    R=[r for r in ROWS if r[0]['star']==s]; run={}; k=0; old=None
    for t in sorted({float(r[0]['mid_time_mjd_tdb']) for r in R}): k+=old is not None and t-old>5; run[t]=k; old=t
    L=sorted({r[1] for r in R}); Q=[[{l:([0]*len(KG),[0]*len(KG)) for l in L} for _ in range(NP)] for _ in range(k+1)]
    for x,l,A,N in R:
        for o in range(NP): n,h=cells(A,N,x,o/NP); a,b=Q[run[float(x['mid_time_mjd_tdb'])]][o][l]; a[:]=map(sum,zip(a,n)); b[:]=map(sum,zip(b,h))
    def gain(off):
        z=[0]*len(KG)
        for l in L:
            u=[Q[r][o][l] for r,o in enumerate(off)]
            for i,(a,b) in enumerate(zip(map(sum,zip(*(q[0] for q in u))),map(sum,zip(*(q[1] for q in u))))):
                if a>0 and b>0: z[i]+=a*a/b
        return max(z)
    z=gain([0]*(k+1)); c=sum(gain([random.randrange(NP) for _ in range(k+1)])>=z for _ in range(T)); print('   %-11s %d runs, gain %.0f: %d of %d'%(s,k+1,z,c,T))
print('8. Planted at known speeds, median recovered, scatter, number of trials'); q={}
for r in rd('planted.csv'): q.setdefault((r['star'],r['what'],int(r['planted_kms'])),[]).append(float(r['recovered_kms']))
for k in sorted(q,key=lambda k:(list(S).index(k[0]),k[1],k[2])): v=sorted(q[k]); n=len(v); m=sum(v)/n; print('   %-11s %-16s %3d: %3.0f, scatter %2.0f, %d'%(*k,(v[n//2]+v[(n-1)//2])/2,(sum((a-m)**2 for a in v)/max(1,n-1))**.5,n))
print('9. Controls, calcium'); C={}
for r in rd('controls.csv'): C.setdefault(r['control'],{}).setdefault((r['mid_time_mjd_tdb'],r['minutes'],r['sigma_inst_kms'],r['line_angstrom']),[]).append((float(r['velocity_kms']),float(r['flux']),1/float(r['error'])))
clock=lambda t,m,s,f,T:dict(lap=((float(t)-T)*f)%1,dx=float(m)/1440*f,sigma_inst_calcium_kms=s)
for c,W in C.items():
    if c.startswith('J1611'): o=orbit([row(clock(*k[:3],11.6571181,59225.98130),k[3],v)[0] for k,v in W.items()]); print('   %s, published 229.5 +- 7.0: half swing %d [%d, %d], mean %d; chi-square gain %.0f, line at rest %.0f, reversed %.0f'%((c,)+o))
    else:
        g=[]; base={k:row(clock(*k[:3],1,0),k[3],v)[0] for k,v in W.items()}
        for s in S: g.append(max(table([(clock(*k[:3],F(s,'ztf_cycles_per_day'),F(s,'time_of_maximum_mjd_tdb')),)+z[1:] for k,z in base.items()],range(100,321,20),range(-120,121,20)).values()))
        print('   white dwarf without companion, %s: %d spectra, gains with the four clocks'%(c,len({k[0] for k in W})),' '.join('%.0f'%a for a in g))
