"""FSC fluxes within 1.5 arcmin of every Hubble-flow supernova, through one IRSA table upload."""
import io
import subprocess

import pandas as pd
from astropy.table import Table

from h0 import ladder
from hosts import DATA

d, cal, _, _ = ladder()
u = d[~cal].drop_duplicates("CID")[["CID", "RA", "DEC"]].rename(columns=str.lower).reset_index(drop=True)
u.insert(0, "idx", range(len(u)))
up = DATA / "iras/hf_upload.xml"
Table.from_pandas(u[["idx", "ra", "dec"]]).write(up, format="votable", overwrite=True)
q = ("SELECT u.idx, f.fnu_60, f.fnu_100, f.fqual_60, f.fqual_100 FROM irasfsc f, TAP_UPLOAD.sn u "
     "WHERE CONTAINS(POINT('ICRS',f.ra,f.dec),CIRCLE('ICRS',u.ra,u.dec,0.025))=1")
out = subprocess.run(["curl", "-sf", "--max-time", "90", "https://irsa.ipac.caltech.edu/TAP/sync", "--form-string", "QUERY=" + q,
                      "--form-string", "FORMAT=csv", "--form-string", "UPLOAD=sn,param:table", "-F", f"table=@{up}"],
                     check=True, capture_output=True, text=True).stdout
assert out.startswith("idx"), out[:300]
m = pd.read_csv(io.StringIO(out)).sort_values("fnu_60", ascending=False).drop_duplicates("idx")
r = u.merge(m, on="idx", how="left").rename(columns={"fnu_60": "f60", "fnu_100": "f100"})
r.drop(columns="idx").to_csv(DATA.parent / "results/hf_fluxes.csv", index=False, float_format="%.6g")
print(len(u), "SNe,", r.f60.notna().sum(), "with an FSC source;", (r.f60 > 0.6).sum(), "above 0.6 Jy; median F100 of matches", r.f100.median())
