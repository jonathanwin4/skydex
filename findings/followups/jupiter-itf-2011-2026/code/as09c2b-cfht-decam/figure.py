"""Render the candidate K residual diagram from the recorded measurements."""
import csv,math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
ROOT=Path(__file__).resolve().parent
with (ROOT/'case-k.csv').open() as f:
    points=[x for x in csv.DictReader(f) if x['scope']=='addition']
with (ROOT/'additions.csv').open() as f:
    obs=list(csv.DictReader(f))
assert len(obs)==len(points)==33 and [r['id'] for r in obs]==[r['id'] for r in points]
def rms(group):
    return math.sqrt(sum(float(r['radial_as'])**2 for r in group)/len(group))
ink='#122f39'; muted='#476671'; line='#d1dfde';paper='#fafbf8'
fig=plt.figure(figsize=(11.2,6.05),facecolor=paper)
fig.text(.043,.91,'as09c2b   /   33 archival positions',fontsize=21,weight='bold',color=ink)
fig.text(.045,.847,'Offsets from James Mifflin’s published orbit for case K, before any refit to these measurements',fontsize=11.5,color=muted)
axis=fig.add_axes([.073,.173,.361,.615],facecolor=paper,aspect='equal')
axis.set_xlim(-1.07,1.07);axis.set_ylim(-1.07,1.07)
for s in axis.spines.values():s.set_visible(False)
axis.set_xticks([-1,-.5,0,.5,1]);axis.set_yticks([-1,-.5,0,.5,1])
axis.tick_params(axis='both',length=0,pad=5,labelsize=10,colors=muted)
axis.axhline(0,c=muted,lw=.85);axis.axvline(0,c=muted,lw=.85)
axis.add_patch(Circle((0,0),1,fill=False,ec='#78a0a4',lw=1.35,ls=(0,(3,2))))
axis.add_patch(Circle((0,0),.5,fill=False,ec=line,lw=1))
axis.set_xlabel('East offset (arcsec)',color=ink,labelpad=5)
axis.set_ylabel('North offset (arcsec)',color=ink,labelpad=4)
table=[('CFHT','2003','#00756b','o'),('CFHT','2011','#66489a','s'),('DECam','2017','#bd521b','^')]
for x,v in [(.505,'Instrument'),(.66,'Year'),(.785,'N'),(.926,'Radial RMS')]:
    fig.text(x,.714,v,fontsize=10.5,color=muted,ha='left' if x<.7 else 'right')
for i,(inst,year,c,m) in enumerate(table):
    group=[p for p,o in zip(points,obs) if o['utc'].startswith(year)]
    axis.scatter([float(p['east_as']) for p in group],[float(p['north_as']) for p in group],marker=m,s=66 if i==2 else 51,c=c,edgecolors='white',linewidths=.75,zorder=3,alpha=.94)
    y=.622-.084*i
    fig.add_artist(plt.Line2D([.48],[y+.009],marker=m,ms=10,color=c))
    for x,v in [(.505,inst),(.66,year),(.785,str(len(group))),(.926,f'{rms(group):.3f}″')]:
        fig.text(x,y,v,fontsize=13,color=ink,ha='left' if x<.7 else 'right')
for y in (.688,.419):
    fig.add_artist(plt.Line2D([.466,.932],[y,y],color=line,lw=1))
for x,v in [(.505,'All additions'),(.785,'33'),(.926,f'{rms(points):.3f}″')]:
    fig.text(x,.352,v,fontsize=13,weight='bold',color=ink,ha='left' if x<.7 else 'right')
fig.text(.474,.251,'The dashed circle marks 1″ from the forecast.',fontsize=11,color=ink)
fig.text(.474,.19,'Each point represents one image. The 14 DECam',fontsize=10.8,color=muted)
fig.text(.474,.15,'measurements share a northeast offset on average.',fontsize=10.8,color=muted)
fig.text(.042,.038,'MoonSearch   /   A. Sibilev      •      Search guided by a separate fit to the same 17 ITF positions. The test is retrospective.',fontsize=9.9,color=muted)
out=ROOT.parents[1]/'assets'/ROOT.name/'case-k.png'
fig.savefig(out,dpi=130)
print(out.name,out.stat().st_size)
