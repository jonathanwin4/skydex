"""Angular size of each background giant, and from it the angular size of the lens (theta_E = theta_star / rho).
The star's J-K colour and K brightness are measured against the red clump of the field around it (VVV; 2MASS for stars too bright for VVV),
turned into an angular radius with the Kervella et al. 2004 giant relation, and divided by a correction found from giants with published radii.
Needs vet/<event>.json from vet.py. Writes star_sizes.csv and lens_sizes.csv."""
import glob, json, time
import numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
# event: RA, Dec
POS = {"KMT-2025-BLG-3184": (268.296125, -31.805639), "KMT-2021-BLG-2019": (265.195042, -26.907950), "KMT-2025-BLG-1134": (267.939667, -28.111189),
       "KMT-2022-BLG-2009": (268.756000, -30.643969), "KMT-2025-BLG-1322": (269.172000, -29.786811), "KMT-2018-BLG-1882": (271.796875, -24.982389),
       "KMT-2018-BLG-0244": (266.576583, -25.045911),
       "KMT-2018-BLG-2309": (270.486583, -28.569561),
       "KMT-2017-BLG-0132": (268.039875, -31.820389),
       "KMT-2017-BLG-0799": (264.879083, -27.297600),
       "KMT-2017-BLG-1022": (266.604000, -24.177881),
       "KMT-2017-BLG-0818": (264.061625, -27.043361),
       "KMT-2017-BLG-0357": (269.695625, -27.651061),
       "KMT-2017-BLG-0726": (264.271333, -28.429581),
       "KMT-2016-BLG-0848": (264.213250, -34.544381),
       "KMT-2016-BLG-1128": (267.110083, -26.141769),
       "KMT-2016-BLG-2057": (265.729458, -33.017019),
       "KMT-2016-BLG-0606": (270.097042, -27.416389),
       "KMT-2021-BLG-0950": (269.080417, -29.118061),
       "KMT-2024-BLG-0792": (268.399208, -29.865311)}
# published angular radii (microarcsec): Gould et al. 2022, arXiv 2204.03269; the last two are published theta_E times the rho fitted here
PUB = {"KMT-2018-BLG-1882": 14.78, "KMT-2018-BLG-0244": 34.25, "KMT-2018-BLG-2309": 6.53, "KMT-2017-BLG-0132": 6.22, "KMT-2017-BLG-0799": 5.71, "KMT-2017-BLG-1022": 38.5, "KMT-2017-BLG-0818": 7.65, "KMT-2017-BLG-0357": 26.9, "KMT-2017-BLG-0726": 4.78, "KMT-2016-BLG-0848": 7.33, "KMT-2016-BLG-1128": 5.49, "KMT-2016-BLG-2057": 7.29, "KMT-2016-BLG-0606": 43.89, "KMT-2021-BLG-0950": 5.43, "KMT-2024-BLG-0792": 15.96}
JK = [.5, .54, .58, .63, .68, .73, .79, .85, .95, 1.01, 1.05, 1.08, 1.13, 1.17, 1.23, 1.26, 1.3]                      # Bessell & Brett 1988, giants
VK = [2.1, 2.16, 2.31, 2.5, 2.7, 3.0, 3.26, 3.6, 3.85, 4.05, 4.3, 4.64, 5.1, 5.96, 6.84, 7.8, 9.0]

def viz(src, ra, dec, out, size):
    q = f"/viz-bin/asu-tsv?-source={src}&-c={ra:.6f}{dec:+.6f}&{size}&-out={out}&-out.add=_r&-out.max=9000"
    for host in ("vizier.cds.unistra.fr", "vizier.cfa.harvard.edu")*2:      # VizieR and its Harvard mirror
        try:
            a = requests.get("https://"+host+q, timeout=60); a.raise_for_status(); t = a.text; break
        except requests.RequestException: time.sleep(1)
    else: raise RuntimeError("VizieR did not answer")
    L = [l for l in t.splitlines() if l and not l.startswith("#")]
    if len(L) < 4: return pd.DataFrame()
    return pd.DataFrame([l.split("\t") for l in L[3:]], columns=L[0].split("\t")).apply(pd.to_numeric, errors="coerce")

def clump(ra, dec):
    v = viz("II/348/vvv2", ra, dec, "Jmag3,Hmag3,Ksmag3", "-c.rm=2.5").dropna(subset=["Jmag3", "Ksmag3"]); v["jk"] = v.Jmag3-v.Ksmag3
    red = v[(v.Ksmag3 > 12) & (v.Ksmag3 < 14.2)]; jk = red.jk.median()
    for _ in range(8): jk = red.jk[abs(red.jk-jk) < .25].median()
    g = v[abs(v.jk-jk) < .25]; kk = np.arange(11.8, 15.3, .02); dens = np.exp(-.5*((kk[:, None]-g.Ksmag3.values)/.12)**2).sum(1)
    ratio = np.log(dens)-np.polyval(np.polyfit(kk, np.log(dens), 1), kk); m = (kk > 12.4) & (kk < 14.4); kr = kk[m][np.argmax(ratio[m])]
    return kr, g.jk[abs(g.Ksmag3-kr) < .2].median()

def size(n):
    ra, dec = POS[n]
    try:
        kr, jr = clump(ra, dec); v = viz("II/348/vvv2", ra, dec, "Jmag3,Hmag3,Ksmag3", "-c.rs=1"); s = viz("II/246/out", ra, dec, "Jmag,Hmag,Kmag", "-c.rs=1.5")
        if len(v) and v.sort_values("_r").iloc[0].Ksmag3 > 11.8: a = v.sort_values("_r").iloc[0]; J, K, src = a.Jmag3, a.Ksmag3, "VVV"
        else: a = s.sort_values("_r").iloc[0]; J, K, src = a.Jmag, a.Kmag, "2MASS"
        K0 = 12.93+K-kr; j0 = .66+J-K-jr
        return dict(event=n, clump_K=kr, clump_JK=jr, J=J, K=K, source=src, K0=K0, JK0=j0, theta_raw=.5e3*10**(.0755*np.interp(j0, JK, VK)+.5170-.2*K0), published=PUB.get(n))
    except Exception as e: return dict(event=n, problem=repr(e)[:80])

if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex: Z = pd.DataFrame(ex.map(size, POS)).set_index("event")
    if "problem" in Z and Z.problem.notna().any(): raise SystemExit("star sizes failed:\n"+Z.problem.dropna().to_string())
    Z["ratio"] = Z.theta_raw/Z.published.astype(float); Z.to_csv("star_sizes.csv")
    r = np.log(Z.ratio.dropna()); br = Z.K0[r.index] < 11; R = []      # very bright giants need a larger correction
    corr = {True: (np.exp(r[br].mean()), r[br].std()), False: (np.exp(r[~br].mean()), max(r[~br].std(), .10))}; print("correction, scatter:", corr)
    for f in sorted(glob.glob("vet/*.json")):
        v = json.load(open(f)); n = v["name"]; a, b = v["free"], v["noblend"]
        if n not in Z.index or not np.isfinite(Z.theta_raw[n]): continue
        c, s = corr[bool(Z.K0[n] < 11)]; th = Z.theta_raw[n]/c; rho, er, tE = a["rho"], a["erho"], a["tE"]
        if n in ("KMT-2021-BLG-2019", "KMT-2025-BLG-1134"):            # share of unlensed light not settled: span the two fits
            er = abs(rho-b["rho"])/2; rho = np.sqrt(rho*b["rho"]); tE = np.sqrt(tE*b["tE"])
        E = th/rho; m = (E/1e3)**2/8.144*1047.6
        R.append(dict(event=n, tE_days=tE, rho=rho, theta_star=th, theta_E=E, e_theta_E=E*np.hypot(s, er/rho), mu_mas_yr=E/1e3/tE*365.25, jupiters_if_lens_at_4kpc=m/.125, jupiters_if_lens_in_bulge=m/.016))
    R = pd.DataFrame(R).round(3); R.to_csv("lens_sizes.csv", index=False); print(R.to_string())
