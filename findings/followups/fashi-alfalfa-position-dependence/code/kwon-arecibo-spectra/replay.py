"""Offline replay and figure, using the distributed channel summaries."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
import numpy as np,pandas as pd
from paired import run
from partial import partition
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter

def verify():
 d=pd.read_csv('measurements.csv')
 m=d.query('scale==1.5')
 a=pd.read_csv('audit_sample.csv').query('Q in [0,-1]')
 assert len(m)==282 and len(a)==284
 assert set(a.agc)-set(m.agc)=={249586,337040}
 assert set(m[m.status!='ok'].agc)=={231980}
 assert m.dRA.abs().max()<1.81 and m.dDec.abs().max()<.19 and m.dV.abs().max()==0
 x=m.merge(a,on='agc',suffixes=('_m','_a'))
 assert np.all(x.DR2==x.fid.notna()) and np.all(x.pair_m==x.pair_a)
 assert ((a.sep==0)==((a.ra==a.DR2_ra)&(a.dec==a.DR2_dec))).all()
 p2=partition()
 pd.testing.assert_frame_equal(p2,pd.read_csv('partition.csv'),check_exact=False,atol=1e-7)
 print(p2.query('subset=="score5"').round(4).to_string(index=False))
 p=run(d)
 pd.testing.assert_frame_equal(p,pd.read_csv('paired.csv'),check_exact=False,atol=1e-7)
 subset=m.query('Q==0 and DR2==0')
 assert len(subset)==85 and (subset.score>=5).sum()==77
 print('Missing FAST match, Arecibo score >=5:',(subset.score>=5).sum(),'of',len(subset))
 print(p.query("scale==1.5")[['test','n','candidate','control','candidate_only','control_only','gap']].round(4).to_string(index=False))
 cubes=pd.read_csv('cube_controls.csv')
 assert set(cubes.agc)=={224310,225319} and (cubes.cz_cube-cubes.ALFALFA_velocity).abs().max()<6.2
 cv=pd.read_csv('coverage.csv')
 assert cv.query('Q==0').match.sum()==0 and cv.query('Q==-1').match.sum()==2
 return p,m
def draw(p,m,out):
 fig=plt.figure(figsize=(10,6.25),facecolor='white')
 navy='#173653';red='#b54c21';aqua='#087b79';gray='#4f687d';line='#dde5ea'
 fig.text(.055,.928,'FAST recovery after checking the Arecibo spectra',color=navy,fontweight='bold',fontsize=18)
 fig.text(.055,.874,'Each row keeps pairs where both sources pass the same spectral test.',color=gray,fontsize=11.5)
 ax=fig.add_axes([.32,.515,.62,.285])
 for i,(k,label) in enumerate([('complete','All measured pairs'),('both5','Scores ≥ 5'),('both5_w80','Scores ≥ 5, weights ≥ 0.8'),('both7','Scores ≥ 7')]):
  row=p.query("scale==1.5 and test==@k").iloc[0]
  c,t=row.candidate/row.n,row.control/row.n;y=3-i
  ax.plot([c,t],[y,y],color='#b3c3cd',lw=3,zorder=1)
  ax.scatter([c,t],[y,y],color=[red,aqua],s=68,zorder=3)
  ax.text(-.035,y,label,ha='right',va='center',fontsize=10.5,color=navy)
  ax.text(c-.022,y,f'{row.candidate}/{row.n}',ha='right',va='center',color=red,fontweight='bold')
  ax.text(t+.022,y,f'{row.control}/{row.n}',ha='left',va='center',color=aqua,fontweight='bold')
 ax.set(ylim=(-.45,3.45),xlim=(0,1.04),yticks=[])
 ax.spines[:].set_visible(False);ax.tick_params(axis='x',colors=gray,length=0)
 ax.xaxis.set_major_formatter(PercentFormatter(1));ax.grid(axis='x',color=line);ax.set_axisbelow(True)
 fig.text(.137,.815,'Candidates',color=red,weight='bold',fontsize=10.5)
 fig.text(.87,.815,'Controls',color=aqua,weight='bold',fontsize=10.5)
 s=pd.read_csv('profiles.csv')
 fig.text(.055,.38,'Arecibo profiles of three candidates absent from the FAST DR2 match list',color=navy,fontweight='bold',fontsize=12.5)
 for i,agc in enumerate([228065,311353,749022]):
  r=m[m.agc==agc].iloc[0];a=s[s.agc==agc];ax=fig.add_axes([.075+.318*i,.115,.255,.178])
  if np.any(a.flux_mJy.isna()):
   ax.axvspan(-160,a.loc[a.flux_mJy.isna(),"offset"].max()+2.73,color="#edf0f2",zorder=-1)
   ax.text(-113,.65*a.flux_mJy.max(),"No data",ha="center",va="center",color=gray,fontsize=8)
  ax.axvspan(-.75*r.width,.75*r.width,color='#ffe9db')
  ax.axhline(0,color='#9bb3c2',lw=.9)
  ax.step(a.offset,a.flux_mJy,where='mid',color=navy,lw=1.25);ax.set_xlim(-160,160);ax.set_xticks([-120,0,120])
  ax.set_title(f'AGC {agc}     score {r.score:.1f}',fontsize=10.2,color=navy)
  ax.tick_params(axis='both',labelsize=8.7,colors=gray,length=2)
  ax.spines[:].set_visible(False)
  if not i:ax.set_ylabel('Flux density (mJy)',color=gray,fontsize=9)
 fig.text(.5,.033,'Velocity relative to the catalog center (km/s)     ·     Shading marks the line window',ha='center',color=gray,fontsize=10)
 fig.savefig(out,dpi=145);plt.close(fig)
if __name__=='__main__':
 p,m=verify()
 draw(p,m,'profiles.png')
