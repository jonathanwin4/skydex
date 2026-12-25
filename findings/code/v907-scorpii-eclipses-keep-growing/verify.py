"""Recomputes the numbers quoted in the entry from the tables in this folder (standard library, a few seconds)."""
import csv,json,math,os,statistics as st
D=os.path.dirname(os.path.abspath(__file__)); T=lambda f:list(csv.DictReader(open(os.path.join(D,f)))); F=float
def check(name,value,low,high,digits=3):
    ok=low<=value<=high; print(('ok   ' if ok else 'WRONG'),name,round(value,digits)); BAD.append(name) if not ok else None
BAD=[]; med=st.median
def cubic(p):   # least-squares curve of the third degree through (x,y)
    M=[[sum(x**(i+j) for x,_ in p) for j in range(4)]+[sum(y*x**i for x,y in p)] for i in range(4)]
    for i in range(4):
        k=max(range(i,4),key=lambda r:abs(M[r][i])); M[i],M[k]=M[k],M[i]
        for r in range(4):
            if r!=i: f=M[r][i]/M[i][i]; M[r]=[a-f*b for a,b in zip(M[r],M[i])]
    return [M[i][4]/M[i][i] for i in range(4)]
E=T('tess_eclipses.csv'); U=[r for r in E if r['used']=='1']; check('TESS eclipses measured',len(E),66,66); check('of these used',len(U),59,59)
# 1. depths
for s,own,qlp in ((39,.057,.060),(66,.158,.171),(93,.288,.305)):
    q=[r for r in U if int(r['sector'])==s and r['eclipse']=='main']; check(f'main eclipse, sector {s}, mag',med(F(r['depth_mag']) for r in q),own-.0006,own+.0006,4); check('   QLP',med(F(r['qlp_depth_mag']) for r in q if r['qlp_depth_mag']),qlp-.0011,qlp+.0011,4)
L=[r for r in T('tess_light_curve.csv') if r['sector']=='13' and r['flagged']=='0']; P=3.7762273; A=[]
for k in range(-190,-175):
    c=59361.8272+k*P; X=[(F(r['mjd_tdb'])-c,F(r['mag'])) for r in L if abs(F(r['mjd_tdb'])-c)<.6]; o=[p for p in X if abs(p[0])>.13]
    if sum(p[0]<0 for p in o)<8 or sum(p[0]>0 for p in o)<8 or sum(abs(p[0])<.05 for p in X)<3: continue
    q=cubic(o); A+=[y-sum(c_*x**i for i,c_ in enumerate(q)) for x,y in X if abs(x)<.03]
check('main eclipse 2019, mag',st.mean(A),.0004,.0014,4)
G=T('tess_difference_images.csv'); m=[med(F(r['star_light_e_per_s']) for r in G if r['sector']==s) for s in ('39','66','91','92','93')]; check("star's own light, largest over smallest of five sectors",max(m)/min(m),1,1.015,4)
# 2. the jump of May 2025
for e,j in (('main',8.6),('second',8.3)):
    a=[r for r in U if r['eclipse']==e and r['sector']=='91' and F(r['mid_mjd_tdb'])<60792]; b=[r for r in U if r['eclipse']==e and r['sector']=='92' and F(r['mid_mjd_tdb'])>60814]; mean=lambda q,c:st.mean(F(r[c]) for r in q if r[c])
    check(f'{e} eclipse later after the passage, minutes',mean(b,'delay_min')-mean(a,'delay_min'),j-.06,j+.06,2); check('   deeper by, per cent',100*(mean(b,'depth_mag')/mean(a,'depth_mag')-1),7.5,8.5,1); check('   QLP, per cent',100*(mean(b,'qlp_depth_mag')/mean(a,'qlp_depth_mag')-1),12,14.5,1)
S9=[r for r in U if r['sector']=='91' and r['eclipse']=='second']; check('already inside sector 91, second eclipse, per cent deeper',100*(F(S9[-1]['depth_mag'])/F(S9[0]['depth_mag'])-1),5,8,1)
def half(s): f=lambda e:med(F(r['delay_min']) for r in U if r['eclipse']==e and int(r['sector'])==s); return f('main')-f('second')
check('second eclipse before the half-way point, 2021, minutes',half(39),14.5,16,1); check('   2023',half(66),20.5,21.5,1); check('   2025',half(93),24,25.5,1)
# 3. steady binaries on the same detectors
C=[r for r in T('tess_steady_binaries.csv') if int(r['sector'])>90]
for s in sorted({r['star'] for r in C}):
    q=[r for r in C if r['star']==s]; x=[F(r['mid_mjd_tdb']) for r in q]; y=[F(r['delay_min']) for r in q]; mx,my=st.mean(x),st.mean(y); b=sum((a-mx)*(c-my) for a,c in zip(x,y))/sum((a-mx)**2 for a in x); check(f'{s}: clock scatter in 2025, minutes',st.pstdev(c-my-b*(a-mx) for a,c in zip(x,y)),0,.4,2); d=lambda k:med(F(r['depth_against_sector92']) for r in q if r['sector']==k); check('   depth in sector 91 against 92',d('91'),.99,1.005)
# 4. orbits: integrate three point masses, our orbit from 21 May 2021 and the published one from 5 April 2025, and compare with the eclipses in TESS
O=json.load(open(os.path.join(D,'three_star_orbits.json'))); g=O['G']; c=O['light_speed_rsun_per_day']
def orbit(s,t1,h):
    M=s['masses']; x=s['positions'][:]; v=s['velocities'][:]; t=s['start_mjd']; w=1/(2-2**(1/3)); W=(w,1-2*w,w); res=[]; passes=[]; m3=M[0]+M[1]; q0=None
    def step(x,v,h):
        for k in W:
            x=[a+k*h/2*b for a,b in zip(x,v)]; a=[0.]*9
            for p,q in ((0,1),(0,2),(1,2)):
                d=[x[3*q+i]-x[3*p+i] for i in range(3)]; r=g/sum(i*i for i in d)**1.5
                for i in range(3): a[3*p+i]+=M[q]*r*d[i]; a[3*q+i]-=M[p]*r*d[i]
            v=[a_+k*h*b for a_,b in zip(v,a)]; x=[a_+k*h/2*b for a_,b in zip(x,v)]
        return x,v
    f=lambda x,v:(x[3]-x[0])*(v[3]-v[0])+(x[4]-x[1])*(v[4]-v[1]); f0=f(x,v)
    while t<t1:
        X,V=step(x,v,h); f1=f(X,V); d=[(M[0]*X[i]+M[1]*X[3+i])/m3-X[6+i] for i in range(3)]; e=[(M[0]*V[i]+M[1]*V[3+i])/m3-V[6+i] for i in range(3)]; q1=sum(a*b for a,b in zip(d,e))
        if q0 is not None and q0<0<=q1 and (not passes or t-passes[-1]>50): passes.append(t+h*q0/(q0-q1))
        q0=q1
        if f0<0<=f1:
            a,b=0.,h
            for _ in range(36):
                m=(a+b)/2; Y=step(x,v,m); a,b=(m,b) if f(*Y)<0 else (a,m)
            Y=step(x,v,b)[0]; res.append((t+b+(M[0]*Y[2]+M[1]*Y[5])/(M[0]+M[1])/c,'second' if Y[5]<Y[2] else 'main'))
        x,v,f0=X,V,f1; t+=h
    return res,passes
for lab,lo,hi in (('fit_to_tess',0,.25),('published_numbers',4,6)):
    R,passes=orbit(O[lab],60857,.006); d=[]; full=[]
    for r in U:
        t=F(r['mid_mjd_tdb'])
        if t<O[lab]['start_mjd']: continue
        full.append(1440*(t-min((x for x,e in R if e==r['eclipse']),key=lambda x:abs(x-t))))
        if t>60771: d.append(full[-1])
    check(f'{lab}: error of the times in 2025, minutes, one constant removed',st.pstdev(d),lo,hi,2)
    if lab=='fit_to_tess': check('   all eclipses since 2021 covered',len(full),59,59); check('   their typical error, minutes, nothing removed',med(abs(x) for x in full),0,.12,2); check('   root mean square, minutes',math.sqrt(st.mean(x*x for x in full)),0,.25,2); check('   closest approaches integrated, mean spacing, days',(passes[-1]-passes[0])/(len(passes)-1),143.95,144.1,2)
check('fit, typical error of all 59 times, minutes',med(abs(F(r['delay_min'])-F(r['fit_delay_min'])) for r in U),.05,.09,2)
# 5. outer period
S=T('outer_period_scan.csv'); b=min(S,key=lambda r:F(r['misfit'])); check('outer period with the smallest misfit, days',F(b['mean_outer_period_d']),143.98,144.1,2); p=min(S,key=lambda r:abs(F(r['mean_outer_period_d'])-142.01)); check('   misfit there',F(b['misfit']),88,96,0); check('   misfit at 142 days',F(p['misfit']),700,800,0); check('   time error at 142 days, minutes',F(p['rms_time_error_min']),2,2.4,2)
Q=O['closest_approaches_mjd']; check('mean spacing of the close passages, days',(Q[-1]-Q[0])/(len(Q)-1),143.98,144.1,2); near=lambda t:min(Q,key=lambda x:abs(x-t)); check('passage of May 2025, MJD',near(60799),60798.6,60799.6,1); check('   with 142.01 days: earlier by, days',near(60799)-(59793.2+7*142.01),11,12,1); check('passage of April 2027, MJD (61519 = 24 April)',near(61519),61518.7,61519.9,1)
Z={r['quantity']:F(r['value']) for r in T('gaia_dr4_values.csv')}; check('Gaia DR4 outer period, days',Z['outer period (d)'],143.61,143.612)
# 6. SPHEREx
X=T('spherex_images.csv'); star=lambda n:[r for r in X if r['star']==n]
def visits(q):
    v={}
    for r in q: v.setdefault(r['visit'],[]).append(r)
    return {k:(st.mean(F(r['dimming_mag']) for r in a),st.mean(F(r['expected_2025_depth_mag']) for r in a),st.mean(F(r['hours_from_mid_eclipse']) for r in a),len(a),st.mean(F(r['mjd_tdb']) for r in a)) for k,a in v.items()}
V=visits(star('V907 Sco')); I={k:a for k,a in V.items() if a[1]>.03}; N=[a[0] for a in V.values() if abs(a[2])>4.8]; check('SPHEREx visits in eclipse',len(I),6,6); check('   clean images',sum(a[3] for a in I.values()),12,12); check('   least dimmed, mag',min(a[0] for a in I.values()),.14,.15); check('   most dimmed, mag',max(a[0] for a in I.values()),.245,.253); check('   of these second eclipses',sum(round((a[4]-60804.3416)/1.88811365)%2 for a in I.values()),5,5); check('visits outside eclipse',len(N),30,30); check('   most dimmed, mag',max(N),.02,.025); check('chance order: one in',math.comb(len(N)+6,6),1.9e6,2e6,0); check('   scatter, mag',st.stdev(N),.009,.013)
for lab,a,b,want in (('September 2025',60900,61000,.267),('March 2026',61000,61200,.352),('August and September 2026',61200,61400,.333)):
    q=[x for x in I.values() if a<x[4]<b]; s=sum(x[1]**2 for x in q); check(f'SPHEREx depth {lab}, mag',sum(x[0]*x[1] for x in q)/s*.2875,want-.003,want+.003)
o=[]
for n in {r['star'] for r in X}-{'V907 Sco'}: v=visits(star(n)); o+=[v[k][0] for k in I if k in v]
check('five other stars at the same times, mean, mag',st.mean(o),-.03,.03); check('   values',len(o),27,29); check('   largest dimming, mag',max(o),.08,.11)
# 7. forecast
W=T('forecast_main_eclipse.csv'); at=lambda y:min(W,key=lambda r:abs(F(r['year'])-y)); check('forecast mid-May 2027, mag',F(at(2027.36)['depth_mag']),.42,.435); passest=lambda m:F(min(W,key=lambda r:abs(F(r['mjd_tdb'])-m))['delay_min']); check('   later between 10 April and 10 May 2027, minutes',passest(61535)-passest(61505),8,9.5,1); check('forecast 2030.5, mag',F(at(2030.5)['depth_mag']),.60,.65)
print('\nALL NUMBERS CONFIRMED' if not BAD else '\nWRONG: '+', '.join(BAD)); raise SystemExit(bool(BAD))
