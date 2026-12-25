"""SDSS DR8 MPA/JHU lines for all bright-Hbeta galaxies. No cut on [O III] 4363 anywhere.
Usage: python3 get_sdss.py 15 1 PART DATA_DIR, for PART = 0, 1, 2, 3 (plate number modulo 4)."""

import subprocess
import sys
import urllib.parse

sql = """select s.specObjID as id,s.plate,s.mjd,s.fiberID as fib,s.ra,s.dec,s.z,s.zErr,i.v_disp as vd,
l.oii_3726_flux as o26,l.oii_3726_flux_err as eo26,l.oii_3729_flux as o29,l.oii_3729_flux_err as eo29,
l.neiii_3869_flux as ne3,l.neiii_3869_flux_err as ene3,l.h_gamma_flux as hg,l.h_gamma_flux_err as ehg,
l.oiii_4363_flux as o43,l.oiii_4363_flux_err as eo43,l.h_beta_flux as hb,l.h_beta_flux_err as ehb,l.h_beta_eqw as ewhb,
l.oiii_4959_flux as o49,l.oiii_4959_flux_err as eo49,l.oiii_5007_flux as o50,l.oiii_5007_flux_err as eo50,
l.oi_6300_flux as o1,l.oi_6300_flux_err as eo1,l.h_alpha_flux as ha,l.h_alpha_flux_err as eha,l.nii_6584_flux as n2,l.nii_6584_flux_err as en2,
l.sii_6717_flux as s17,l.sii_6717_flux_err as es17,l.sii_6731_flux as s31,l.sii_6731_flux_err as es31,l.h_gamma_cont as chg,l.oiii_4363_cont as c43,
l.sigma_balmer as sb,l.sigma_forbidden as sf,e.bptclass as bpt,e.lgm_tot_p50 as lgm,e.oh_p50 as oh,i.reliable as rel
from galSpecLine l join SpecObjAll s on s.specObjID=l.specObjID join galSpecExtra e on e.specObjID=l.specObjID join galSpecInfo i on i.specObjID=l.specObjID
where s.sciencePrimary=1 and l.h_beta_flux>%s*l.h_beta_flux_err and l.h_beta_flux_err>0 and l.oiii_5007_flux>%s*l.h_beta_flux and s.z between 0.005 and 0.35 and s.plate%%4=%d"""
hb, r3, part = sys.argv[1], sys.argv[2], int(sys.argv[3])
u = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch?" + urllib.parse.urlencode(
    dict(cmd=" ".join((sql % (hb, r3, part)).split()), format="csv")
)
f = f"{sys.argv[4]}/sdss_{part}.csv"
subprocess.run(["curl", "-sS", "-m", "170", "-o", f, u])
d = open(f).read()
print(f, len(d), d[:300] if len(d) < 2000 else d.count("\n"))
