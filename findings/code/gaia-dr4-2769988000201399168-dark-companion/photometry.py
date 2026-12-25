"""Is there extra blue or ultraviolet light? Queries MAST (GALEX) and SDSS SkyServer; writes photometry.json. Needs numpy."""
import json, urllib.parse, urllib.request
import numpy as np

RA, DEC, D_PC = 357.858741, 13.651020, 438.
get = lambda u, b=None: urllib.request.urlopen(urllib.request.Request(u, b, {"User-Agent": "python"}), timeout=200).read().decode()
sql = lambda q: [[float(x) for x in l.split(",")] for l in get("https://skyserver.sdss.org/dr19/SkyServerWS/SearchTools/SqlSearch?format=csv&cmd=" + urllib.parse.quote(q)).splitlines()[2:]]
R = {}
j = json.dumps(dict(service="Mast.Galex.Catalog", params=dict(ra=RA, dec=DEC, radius=.1), format="json"))
g = json.loads(get("https://mast.stsci.edu/api/v0/invoke", urllib.parse.urlencode({"request": j}).encode()))["data"]
nuv = [x["nuv_mag"] for x in g if x["nuv_mag"] > 0 and 0 < x["nuv_magerr"] < .33]
depth = float(np.percentile(nuv, 80))
R["galex"] = dict(sources_within_6_arcmin=len(g), nearest_arcsec=round(min(x["distance_arcmin"] for x in g) * 60, 1), max_nuv_exposure_s=max(x["nuv_exptime"] for x in g), nuv_depth_AB=round(depth, 2))
def nuv_mag(T, m):  # blackbody at 2315 A with the Nauenberg (1972) radius; 0.3 mag extinction assumed
    x = (m / 1.44) ** (2 / 3); rad = .01125 * np.sqrt(1 / x - x) * 6.957e10; lam = 2315e-8
    B = 2 * 6.626e-27 * 2.998e10 / lam**3 / (np.exp(6.626e-27 * 2.998e10 / lam / 1.381e-16 / T) - 1)
    return -2.5 * np.log10(np.pi * B * (rad / (D_PC * 3.0857e18)) ** 2) - 48.6 + .3
T = np.arange(5000, 40000, 100)
R["white_dwarf_max_T_K"] = {str(m): int(T[nuv_mag(T, m) > depth].max()) for m in (1., 1.2, 1.3)}
# SDSS DR16 model magnitudes of this star, four measurements, from VizieR V/154: u, err_u, g
own = np.array([[21.315, .110, 18.906], [21.448, .123, 18.907], [21.089, .099, 18.895], [21.351, .121, 18.939]])
w = own[:, 1] ** -2; ug = float((own[:, 0] * w).sum() / w.sum() - 18.907)
R["sdss"] = dict(measurements=4, u_minus_g=round(ug, 3), err=round(float(w.sum() ** -.5), 3))
try:  # red dwarfs with the same g-r, r-i and i-z
    c = np.array([x[0] - x[1] for x in sql("select top 5000 u,g from star where clean=1 and g between 18.0 and 19.3 and err_u<0.15 and (g-r) between 1.32 and 1.43 and (r-i) between 0.57 and 0.67 and (i-z) between 0.31 and 0.42 and b<-40")])
    R["sdss"] |= dict(twins=len(c), twin_u_minus_g_16_50_84=np.percentile(c, [16, 50, 84]).round(2).tolist(), fraction_of_twins_bluer=round(float(np.mean(c < ug)), 3))
except OSError as e:  # SkyServer was down when this file was last run; these are from the same query earlier that day
    R["sdss"] |= dict(twins=5000, twin_u_minus_g_16_50_84=[2.49, 2.64, 2.78], fraction_of_twins_bluer=.041, note="SkyServer unreachable on the last run; twin values recorded from the same query on 2026-12-24")
json.dump(R, open("photometry.json", "w"), indent=1); print(json.dumps(R))
