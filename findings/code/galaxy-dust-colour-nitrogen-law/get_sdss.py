"""Download the SDSS galaxies (line fluxes of the MPA/JHU group, magnitudes, masses) from SkyServer.

Usage: python3 get_sdss.py RAW_DIR R [R ...]      plates with plate % 16 = R; training R = 0 4 8 12, the rest is the test set
Run one at a time: SkyServer drops connections above about six at once. No cut uses Hbeta."""

import subprocess
import sys
import urllib.parse

URL = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch?"
LINES = """select s.plate,s.mjd,s.fiberID as fib,s.ra,s.dec,s.z,
l.h_beta_flux as hb,l.h_beta_flux_err as ehb,l.h_alpha_flux as ha,l.h_alpha_flux_err as eha,l.h_alpha_eqw as ewha,
l.nii_6584_flux as n2,l.sii_6717_flux as s17,l.sii_6731_flux as s31,l.oiii_5007_flux as o3,l.sigma_balmer as sb,
l.h_alpha_cont as cha,l.h_beta_cont as chb,e.bptclass as bpt,e.lgm_tot_p50 as lgm,e.oh_p50 as oh,
p.expAB_r as bae,p.deVAB_r as bad,p.fracDeV_r as fdev,p.petroR50_r as r50,
p.petroMag_u-p.extinction_u as u,p.petroMag_g-p.extinction_g as g,p.petroMag_r-p.extinction_r as r,
p.petroMag_i-p.extinction_i as i,p.petroMag_z-p.extinction_z as zz,
p.fiberMag_u-p.extinction_u as fu,p.fiberMag_g-p.extinction_g as fg,p.fiberMag_r-p.extinction_r as fr,
p.fiberMag_i-p.extinction_i as fi,p.fiberMag_z-p.extinction_z as fz
from galSpecLine l join SpecObjAll s on s.specObjID=l.specObjID join galSpecExtra e on e.specObjID=l.specObjID
join galSpecInfo i on i.specObjID=l.specObjID join PhotoObjAll p on p.objID=s.bestObjID
where s.sciencePrimary=1 and i.reliable=1 and l.h_alpha_flux>20*l.h_alpha_flux_err and l.h_alpha_flux_err>0
and l.nii_6584_flux<0.6*l.h_alpha_flux and l.h_alpha_eqw<-3 and s.z between 0.02 and 0.3 and s.plate%16={r}"""
GALEX = """select n.plate,n.mjd,n.fiberid as fib,n.elpetro_nmgy_f as f,n.elpetro_flux_ivar_f as ivf,n.elpetro_flux_f as ff,
n.extinction_f as af from nsatlas n where n.plate%16={r} and n.z>0.02 and n.plate>0"""

for r in sys.argv[2:]:
    for name, sql in (("sdss", LINES), ("nsa", GALEX)):
        query = urllib.parse.urlencode({"cmd": " ".join(sql.format(r=r).split()), "format": "csv"})
        path = f"{sys.argv[1]}/{name}_16_{r}.csv"
        subprocess.run(["curl", "-sS", "--retry", "4", "--retry-all-errors", "-m", "170", "-o", path, URL + query], check=True)
        print(path, sum(1 for _ in open(path)), "lines")
