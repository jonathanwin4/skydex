"""Recomputes the numbers quoted for BD+29 2346 and compares them with results.json. Standard library only, under ten seconds.

The draws_*.csv files are samples of the orbit from fit_orbit.py (numpy), which fits gaia_transits.csv, apogee_visits.csv and
sophie_elodie_velocities.csv. Everything below them is computed here: masses, velocities, chi2, dates. Times are days from J2017.5 = BJD 2457936.875."""
import csv, datetime, json, math, random, sys
from pathlib import Path
from statistics import NormalDist, mean
H = Path(__file__).resolve().parent; rng = random.Random(4)
YR, AU_YR, T0, MJ = 365.25, 29.784692, 2457936.875, 1047.5655      # days; km/s for 1 au per year; time zero; Jupiter masses in a solar mass
HOST, LIMIT, FLOOR, ZERO = (.93, .03), 78.5, .072, .384            # host mass; highest published hydrogen-burning limit; km/s scatter of single visits; APOGEE minus SOPHIE


def table(name): return [{k: float(v) if v.replace(".", "").replace("-", "").replace("e", "").isdigit() else v for k, v in r.items()} for r in csv.DictReader((H/name).open())]
def q(v, p): v = sorted(v); i = p*(len(v)-1); j = min(int(i), len(v)-2); return v[j]+(i-j)*(v[j+1]-v[j])
def pm(v): return q(v, .5), (q(v, .84)-q(v, .16))/2


def shape(t, P, e, Tp, w):
    """Velocity of the star per unit amplitude, without the systemic part."""
    M = (2*math.pi*(t-Tp)/P+math.pi) % (2*math.pi)-math.pi; E = M+math.copysign(.85*e, M)
    for _ in range(50):
        d = (E-e*math.sin(E)-M)/(1-e*math.cos(E)); E -= d
        if abs(d) < 1e-9: break
    z = 1-e*math.cos(E); return (math.cos(E)-e)/z*math.cos(w)-math.sqrt(1-e*e)*math.sin(E)/z*math.sin(w)+e*math.cos(w)


def orbit(r): return r["period_d"], r["eccentricity"], r["t_periastron_d"], math.radians(r["omega_deg"])
def K1(r, kappa=True): return (r["kappa"] if kappa else 1)*AU_YR*r["a_phot_mas"]/r["parallax_mas"]*math.sin(math.radians(r["inclination_deg"]))/(r["period_d"]/YR)/math.sqrt(1-r["eccentricity"]**2)
def func(r, kappa=False): return ((r["kappa"] if kappa else 1)*r["a_phot_mas"]/r["parallax_mas"])**3/(r["period_d"]/YR)**2      # m2^3/(m1+m2)^2, solar masses


def m2(f, m1):
    m = (f*m1*m1)**(1/3)
    for _ in range(25): m = (f*(m1+m)**2)**(1/3)
    return m*MJ


def inverse(A):
    n = len(A); B = [list(a)+[float(i == j) for j in range(n)] for i, a in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(B[k][i])); B[i], B[p] = B[p], B[i]; d = B[i][i]; B[i] = [x/d for x in B[i]]
        for k in range(n):
            if k != i and B[k][i]: g = B[k][i]; B[k] = [x-g*y for x, y in zip(B[k], B[i])]
    return [b[n:] for b in B]


def chi2(r, W):
    """chi2 of r with inverse covariance W after the best constant is taken out."""
    a = [sum(w*x for w, x in zip(row, r)) for row in W]; return sum(x*y for x, y in zip(a, r))-sum(a)**2/sum(map(sum, W))


def poly(t, v, s, deg):
    """chi2 of a polynomial."""
    X = [[((x-150)/500)**k for k in range(deg+1)] for x in t]; N = inverse([[sum(a[i]*a[j]/e**2 for a, e in zip(X, s)) for j in range(deg+1)] for i in range(deg+1)]); b = [sum(a[i]*y/e**2 for a, y, e in zip(X, v, s)) for i in range(deg+1)]
    c = [sum(x*y for x, y in zip(n, b)) for n in N]; return sum(((y-sum(p*z for p, z in zip(c, a)))/e)**2 for a, y, e in zip(X, v, s))


def predict(draws, label):
    """Gaia's predicted velocities at the APOGEE dates against the measured ones. Free: a constant, and which way the star moves (positions cannot tell)."""
    V = [[K1(r, False)*shape(x, *orbit(r)) for x in ta] for r in draws]; n = len(ta); mu = [mean(c) for c in zip(*V)]; D = [[x-mean(v) for x in v] for v in V]; m = [mean(c) for c in zip(*D)]
    C = [[sum((d[i]-m[i])*(d[j]-m[j]) for d in D)/len(D)+(sa[i]**2 if i == j else 0) for j in range(n)] for i in range(n)]; W = inverse(C); dr = pm([mean(v[:5])-v[15] for v in V])
    print(f"{label}: predicted drop 2016 to 2019 {dr[0]:.2f} +- {dr[1]:.2f} km/s; chi2 {chi2([x-y for x, y in zip(va, mu)], W):.1f} for {n-1} degrees of freedom, {chi2([x+y for x, y in zip(va, mu)], W):.0f} for the opposite motion"); return dr, chi2([x-y for x, y in zip(va, mu)], W), mu, W


A, S, G = table("apogee_visits.csv"), table("sophie_elodie_velocities.csv"), json.load((H/"gaia_dr4_orbit.json").open()); ta, va, raw = ([a[k] for a in A] for k in ("t_days", "v_corrected_kms", "v_published_kms")); sa = [math.hypot(a["e_published_kms"], FLOOR) for a in A]
J, JD, GA, GO, JW, NE = (table(f"draws_{n}.csv") for n in ("joint", "joint_dark", "gaia_apogee", "gaia_only", "joint_wide", "no_elodie")); R = {}
keys = dict(P="period_d", e="eccentricity", Tp="t_periastron_d", omega="omega_deg", i="inclination_deg", a_phot="a_phot_mas")
for k, c in keys.items(): R[k] = pm([r[c] for r in J])
R["K1"] = pm([K1(r) for r in J]); R["aphot_over_a1"] = pm([1/r["kappa"] for r in J])
mass = lambda D, k=False: [m2(func(r, k), rng.gauss(*HOST)) for r in D for _ in range(4)]; M = mass(J); R["M2"] = pm(M); R["M2_low95"], R["M2_high95"] = (q(M, .025), 0), (q(M, .975), 0)
below = lambda D, lim, k=False: mean(NormalDist(*HOST).cdf(math.sqrt((lim/MJ)**3/func(r, k))-lim/MJ) for r in D)      # share of the draws and of the host masses with a companion below lim
for lim in (78.5, 76.5, 73.4, 70.2): R[f"P_below_{lim}"] = (below(J, lim), 0)
R["M2_dark_in_fit"], R["M2_from_velocities"], R["M2_gaia_apogee"] = pm(mass(JD)), pm(mass(J, True)), pm(mass(GA)); R["P_gaia_apogee"] = pm([r["period_d"] for r in GA])
for e, k in ((.864, "M2_at_e_0.864"), (.881, "M2_at_e_0.881")): R[k] = (mean(m2(func(r), HOST[0]) for r in J if abs(r["eccentricity"]-e) < .005), 0)
light = [x/(1-x) for r in J for x in [m2(func(r), HOST[0])/MJ/(HOST[0]+m2(func(r), HOST[0])/MJ)*(1-1/r["kappa"])]]; R["light_ratio_max95"] = (q([x for x in light if x > 0], .95), 0)      # light of the companion over the star's in G; only positive values are possible
R["semi_major_axis_au"] = pm([((HOST[0]+m2(func(r), HOST[0])/MJ)*(r["period_d"]/YR)**2)**(1/3) for r in J])
R["drop_measured"] = (mean(va[:5])-va[15], math.sqrt(sum(s*s for s in sa[:5])/25+sa[15]**2)); R["drop_without_plate_correction"] = (mean(raw[:5])-raw[15], R["drop_measured"][1])
for n, k in enumerate(("constant", "line", "parabola")): R["chi2_"+k] = (poly(ta, va, sa, n), 0)
R["drop_predicted"], c, mu, W = predict(GO, "Gaia positions, fitted here"); R["chi2_prediction"] = (c, 0)
o = G["Orbital"]; idx = [o["parameters"].index(k) for k in ("semi_major_axis", "arg_periastron", "inclination", "eccentricity", "period", "t_periastron", "parallax")]; C = [[o["correlation_matrix"][i][j]*o["errors"][i]*o["errors"][j] for j in idx] for i in idx]; L = [[0.]*7 for _ in idx]
for i in range(7):
    for j in range(i+1): s = C[i][j]-sum(L[i][k]*L[j][k] for k in range(j)); L[i][j] = math.sqrt(s) if i == j else s/L[j][j]
pub = []
while len(pub) < 3000:      # the published orbit and its covariance; omega + 180 deg is the branch that APOGEE picks
    z = [rng.gauss(0, 1) for _ in idx]; x = [o["values"][i]+sum(l*y for l, y in zip(row, z)) for i, row in zip(idx, L)]
    if .3 < x[3] < .97: pub.append(dict(a_phot_mas=x[0], omega_deg=x[1]+180, inclination_deg=x[2], eccentricity=x[3], period_d=x[4], t_periastron_d=x[5], parallax_mas=x[6]-G["gaia_source"]["tentative_parallax_bias"], kappa=1))
R["drop_predicted_published"], c, _, _ = predict(pub, "Gaia's published orbit"); R["chi2_prediction_published"] = (c, 0)
sim = lambda: (lambda P, z, e: (P, e, rng.random()*P, 2*math.pi*rng.random(), 212.91*.88*z*math.sqrt(1-rng.uniform(-1, 1)**2)*(.88*(1+z))**(-2/3)*P**(-1/3)/math.sqrt(1-e*e)))(next(p for p in iter(lambda: 10**rng.gauss(5.03, 2.28), 0) if 100 < p < 1e8), rng.uniform(.08, 1), rng.uniform(0, .9)); like = hit = 0
for _ in range(120000):     # small repeat of chance_match.py: unrelated companions with a drop within 20% of ours that match Gaia's prediction
    *u, k = sim(); f = lambda i: k*shape(ta[i], *u)+rng.gauss(0, sa[i]); first = [f(i) for i in range(5)]; last = f(15)
    if abs((mean(first)-last)/R["drop_measured"][0]-1) < .2: like += 1; v = first+[f(i) for i in range(5, 15)]+[last]; hit += chi2([x-y for x, y in zip(v, mu)], W) < 24.996
B = json.load((H/"chance_match.json").open()); print(f"Unrelated companions with a drop like ours that match: {hit} of {like} here ({100*hit/like:.1f}%); chance_match.py: {100*B['APOGEE']['share_of_those']:.1f}% with APOGEE, {100*B['APOGEE, SOPHIE, ELODIE']['share_of_those']:.2f}% with SOPHIE and ELODIE")
R["chance_apogee"], R["chance_all"] = (B["APOGEE"]["share_of_those"], 0), (B["APOGEE, SOPHIE, ELODIE"]["share_of_those"], 0); quick = abs(hit/like-B["APOGEE"]["share_of_those"]) < 4*math.sqrt(hit)/like
season = {s: mean(r["v_published_kms"]+r["shift_kms"] for r in S if str(r["season"]).startswith(s)) for s in ("2011", "2012", "2002")}; R["sophie_change"] = (season["2012"]-season["2011"], .036*math.sqrt(2)); d = [K1(r)*(shape(2456015-T0, *orbit(r))-shape(2455627.9-T0, *orbit(r))) for r in GA]; R["sophie_change_predicted"] = pm(d)
T = [r["t_periastron_d"]+2*r["period_d"] for r in J]; R["next_periastron_bjd"] = (pm(T)[0]+T0, pm(T)[1]); r = dict(zip(keys.values(), (R[k][0] for k in keys))); r.update(parallax_mas=11.302, kappa=1/R["aphot_over_a1"][0])
day = lambda x: (datetime.datetime(2000, 1, 1, 12)+datetime.timedelta(days=x-2451545)).date(); g = range(-400, 401); c = [K1(r)*shape(r["t_periastron_d"]+x, *orbit(r)) for x in g]; lo, hi = c.index(min(c)), c.index(max(c)); tenth = lambda y: next(x for x, z in zip(g[lo:], c[lo:]) if z > min(c)+y*(max(c)-min(c)))
print(f"Next periastron {day(R['next_periastron_bjd'][0])} +- {R['next_periastron_bjd'][1]:.0f} d; the velocity climbs {max(c)-min(c):.1f} km/s, 80% of it from {-tenth(.1)} d before to {tenth(.9)} d after periastron"); late = [r["t_periastron_d"]+2*r["period_d"]+T0 for r in J if r["period_d"] < 2540]; R["next_periastron_second_period_bjd"] = (q(late, .5), 0); print(f"With the second period, near {q([r['period_d'] for r in J if r['period_d'] < 2540], .5):.0f} d: {day(q(late, .5))}")
R["next_periastron_error_without_elodie_d"] = (pm([r["t_periastron_d"]+2*r["period_d"] for r in NE])[1], 0); R["P_without_elodie"] = pm([r["period_d"] for r in NE])
x, y = [m2(func(r), HOST[0]) for r in J], [2*K1(r) for r in J]; R["climb_kms"] = pm(y); mx, my = mean(x), mean(y)
b = sum((p-mx)*(z-my) for p, z in zip(x, y))/sum((p-mx)**2 for p in x); R["climb_at_limit_kms"] = (my+b*(LIMIT-mx), 0)      # straight line through the draws, read at 78.5 Jupiter masses
V = table("gaia_rvs_velocities.csv"); p = o["values"]; s = [shape(a["t_days"], p[10], p[9], p[11], math.radians(p[6]+180)) for a in V]; w = [a["e_kms"]**-2 for a in V]; ws = sum(w); ms, mv = sum(a*b for a, b in zip(w, s))/ws, sum(a*b["v_kms"] for a, b in zip(w, V))/ws; den = sum(a*(b-ms)**2 for a, b in zip(w, s))
R["K1_gaia_spectra"] = (sum(a*(b-ms)*(d["v_kms"]-mv) for a, b, d in zip(w, s, V))/den, den**-.5); R["share_P_near_2497"] = (mean(r["period_d"] < 2540 for r in J), 0)
R["M2_gaia_only"], R["M2_wide"], R["e_wide"], R["K1_wide"], R["M2_published_orbit"] = pm(mass(GO)), pm(mass(JW)), pm([r["eccentricity"] for r in JW]), pm([K1(r) for r in JW]), pm(mass(pub)); R["P_below_70.2_from_velocities"] = (below(J, 70.2, True), 0)
f = 1.036149e-7*p[10]*1.6391376**3*(1-p[9]**2)**1.5/math.sin(math.radians(p[8]))**3; R["census_mass"] = (m2(f, G["nss_masses"]["m1"]), 0)      # the public census: its velocity amplitude 1.639 km/s with Gaia's orbit and host mass
print(f"\n{'quantity':40s}{'recomputed':>22s}{'quoted':>22s}"); bad = []; Q = json.load((H/"results.json").open())["quoted"]
for k, x in Q.items():
    v, s = R[k]; ok = abs(v-x["value"]) <= x["tolerance"] and ("error" not in x or abs(s-x["error"]) <= .15*x["error"]+x.get("rounding", 0)); bad += [] if ok else [k]
    print(f"{k:40s}{v:14.4f}"+(f" +- {s:.4f}" if s else " "*11)+f"{x['value']:14}"+(f" +- {x['error']}" if "error" in x else "")+("" if ok else "   DIFFERS"))
for k in R:
    if k not in Q: print(f"{k:40s}{R[k][0]:14.4f} +- {R[k][1]:.4f}   (not quoted)")
print("\nALL QUOTED NUMBERS REPRODUCED" if not bad and quick else f"\nNOT REPRODUCED: {bad or 'quick simulation'}"); sys.exit(bool(bad) or not quick)
