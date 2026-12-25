"""Recounts the numbers quoted in this entry from the files in this folder and compares them with numbers.csv. Standard library only.   python3 verify.py

star.csv: position, period, mid-eclipse time and eclipse width. The last three are our fit of the ZTF light curve alone; ATLAS played no part. They are inputs here.
Everything below counts from this one ephemeris.
ztf_points.csv: ZTF DR23 detections (D, magnitude minus the band median) and usable exposures with no detection (M), whose 50% detection limit is at least
0.5 mag below the star (limit minus the band median). Mid-exposure, as heliocentric MJD and as BJD_TDB.
ztf_alerts.csv: every public ZTF alert of the star, with the place of the lost light against the star's Gaia position, moved to mid-2018.
atlas_points.csv: the star as we measured it on public ATLAS images (mid-exposure BJD_TDB, site, flux and error in microjansky, filter c or o).
atlas_comparison_points.csv: three nearby stars on the same images. ztf_image_points.csv: the star as we measured it on ZTF's own images.
gaia_transits.csv: Gaia DR4 epoch photometry, G band, times turned into BJD_TDB. ptf_images.csv, ptf_ordinary_stars.csv: the star and ordinary stars on images of the
Palomar Transient Factory, each against its own normal light. atlas_false_alarm_test.csv: the ATLAS test on ordinary white dwarfs.
companion_light.csv: the star in the infrared and a model of a lone white dwarf. companion_types.csv: median absolute magnitudes of field dwarfs of each type (VizieR
J/ApJS/234/1) and how much light like theirs the red end of the DESI spectrum holds at 9500 Angstrom, in units of the white dwarf's. desi_velocities.csv: the two DESI exposures.
keck_velocities.csv: the white dwarf's barycentric velocity in 22 pairs of exposures of LRIS on Keck I, 2023-01-15 UTC, mid-exposure times, frames named as in the Keck Observatory Archive
(programme C274, PI Vanderbosch); slit offset = place of the star in the slit from the telluric bands in its own light. keck_velocities_second.csv: the blue exposures reduced and measured a second time, independently, velocities relative to their mean. keck_versions.csv: the amplitude measured in other ways.
star.csv also gives the white dwarf's mass and the inclination used for the companion's mass; the latter comes from the shape of the eclipse.
companion_models.py fits companions to the light curve (needs numpy); this program does not run it.

In eclipse = within half the eclipse width of predicted mid-eclipse; outside = beyond 1.5 widths. Normal light = median flux outside, per filter.
ATLAS exposure below half light = flux under half the normal light. Depth = 1 - weighted mean flux in eclipse / normal light; its error is scaled to the scatter outside.
A comparison star counts as measured on an exposure if it has a point in the same filter within 5 seconds.
ZTF light curve: faint or missing = no detection, or at least 0.2 mag and three times the error below the band median.
Nights go by the local date at the telescope, evening to morning. Exposures with the same local date count as one night, also at two sites."""
import csv, math, random, sys
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median
H = Path(__file__).parent; read = lambda n: list(csv.DictReader((H/n).open(encoding="utf-8"))) if (H/n).exists() else []
S = read("star.csv")[0]; WIDTH = float(S["width_min"]); FAINT = float(S["faint_mag"]); month = lambda mjd: (datetime(1858, 11, 17)+timedelta(days=mjd)).strftime("%B %Y")
P, T0 = float(S["period_h"])/24, float(S["mid_eclipse_bjd_tdb"]); PM = P*1440
SITE = {"Mauna Loa": -155.576, "Haleakala": -156.257, "Sutherland": 20.8105, "El Sauce": -70.765, "Palomar": -116.865}      # longitude east, degrees
night = lambda jd, site: math.floor(jd-2400000.5+.5+SITE[site]/360)      # changes at local noon
PHASES = [k/100 for k in range(7, 94, 2) if not (21 < k < 29 or 43 < k < 57 or 71 < k < 79)]      # 32 phases, away from the eclipse, half an orbit and the quarters


def fold(t): n = round((t-T0)/P); return (t-T0-n*P)*1440, n


def atlas(points):
    """(minutes from predicted mid-eclipse, share of normal light, error, cycle, time, site, filter) of every ATLAS exposure, and how far the scatter outside eclipse exceeds the errors"""
    v = [(*fold(float(r["bjd_tdb_mid"])), float(r["flux_ujy"]), float(r["err_ujy"]), float(r["bjd_tdb_mid"]), r["band"], r.get("site")) for r in points]
    level = {b: median(x[2] for x in v if x[5] == b and abs(x[0]) > 1.5*WIDTH) for b in {x[5] for x in v}}; v = [(m, f/level[b], e/level[b], n, t, site, b) for m, n, f, e, t, b, site in v]
    pull = [(x[1]-1)/x[2] for x in v if abs(x[0]) > 1.5*WIDTH]; return v, max(1, 1.4826*median(abs(p-median(pull)) for p in pull)), level


def loss(q, k): w = [x[2]**-2 for x in q]; return 100*(1-sum(x[1]*z for x, z in zip(q, w))/sum(w)), 100*k/math.sqrt(sum(w))


def mean(x, e):      # plain mean; error from the scatter or from the errors of the exposures, whichever is larger
    m = sum(x)/len(x); return 100*m+0, 100*max(math.sqrt(sum((u-m)**2 for u in x)/(len(x)-1)/len(x)) if len(x) > 1 else 0, math.sqrt(sum(u*u for u in e))/len(e))


def numbers():
    out = []; add = lambda key, value, what: out.append((key, str(value), what)); W = WIDTH
    # ZTF light curve
    Z = read("ztf_points.csv"); inside, away, part = [], [], []
    for r in Z:
        t = float(r["bjd_tdb_mid"]); m, n = fold(t); faint = r["kind"] == "M" or (float(r["dmag"]) >= FAINT and float(r["dmag"]) >= 3*float(r["err"]))
        if abs(m) < W/2: inside.append((faint, night(t, "Palomar")))
        elif abs(m) > 1.5*W: away.append(faint)
        part += [(f, faint) for f in (.25, .5, .75) if abs(m % PM-f*PM) < W/2]
    t = [float(r["bjd_tdb_mid"])-2400000.5 for r in Z]; add("ztf_first", month(min(t)), "first ZTF exposure searched"); add("ztf_last", month(max(t)), "last ZTF exposure searched")
    add("ztf_faint", sum(v[0] for v in inside), "ZTF light curve: faint or missing in eclipse"); add("ztf_in", len(inside), "ZTF light curve: usable exposures in eclipse"); add("ztf_nights", len({v[1] for v in inside if v[0]}), "local nights with the star faint or missing in eclipse")
    add("ztf_out_faint", sum(away), "ZTF light curve: faint or missing outside"); add("ztf_out", f"{len(away):,}", "ZTF light curve: usable exposures outside")
    for k, f in (("quarter", .25), ("half", .5), ("three_quarters", .75)): add(k+"_ztf_faint", sum(b for a, b in part if a == f), f"ZTF light curve: faint or missing within half an eclipse width of phase {f}"); add(k+"_ztf", sum(a == f for a, b in part), "ZTF light curve: usable exposures there")
    add("skipped_ztf_faint", sum(b for a, b in part), "ZTF light curve: faint or missing within half an eclipse width of a quarter, half or three quarters of an orbit"); add("skipped_ztf", len(part), "ZTF light curve: usable exposures there")
    add("ztf_brightest", f"{-min(float(r['dmag']) for r in Z if r['kind'] == 'D'):.1f}", "largest rise above normal in any ZTF detection, mag")
    # ZTF alerts
    cyc, off = {}, []
    for r in read("ztf_alerts.csv"):
        m, n = fold(float(r["bjd_tdb_mid"]))
        if r["sign"] != "-1": continue
        off.append((abs(m), float(r["east_arcsec"]), float(r["north_arcsec"]), r["arcsec_from_neighbour"]))
        if r["after_searched_data"] == "1": cyc.setdefault(n, []).append(abs(m))
    add("later_cycles", len(cyc), "cycles with ZTF alerts of a fading star after the searched data"); add("later_on_time", sum(min(v) < W/2+1.0 for v in cyc.values()), "of these, no more than 1.0 min outside half the eclipse width")
    add("alerts", len(off), "ZTF alerts of a fading star"); add("alerts_rising", sum(r["sign"] == "1" for r in read("ztf_alerts.csv")), "ZTF alerts of a brighter star")
    if off: add("alert_offset", f"{math.hypot(sum(x[1] for x in off)/len(off), sum(x[2] for x in off)/len(off)):.1f}", "mean place of the lost light against the star, arcsec"); add("alert_farthest", f"{max(math.hypot(x[1], x[2]) for x in off):.1f}", "the farthest single alert, arcsec")
    if off and off[0][3]: add("alert_neighbour", f"{min(float(x[3]) for x in off):.1f}", "smallest distance of an alert from the neighbour, arcsec")
    # ATLAS
    A = read("atlas_points.csv"); v, k, level = atlas(A); I = [x for x in v if abs(x[0]) < W/2]; O = [x for x in v if abs(x[0]) > 1.5*W]; low = [x for x in I if x[1] < .5]; olow = sum(x[1] < .5 for x in O); d, e = loss(I, k); J = lambda x: x[4]-2400000.5
    add("atlas_n", f"{len(v):,}", "ATLAS exposures measured"); add("atlas_first", month(min(map(J, v))), "first ATLAS exposure"); add("atlas_last", month(max(map(J, v))), "last ATLAS exposure")
    add("atlas_faint", len(low), "ATLAS exposures in eclipse below half light"); add("atlas_in", len(I), "ATLAS exposures in eclipse"); add("atlas_nights", len({night(x[4], x[5]) for x in low}), "local nights of those below half light")
    add("atlas_out_faint", olow, "ATLAS exposures outside below half light"); add("atlas_out", len(O), "ATLAS exposures outside"); add("atlas_out_pct", f"{100*olow/len(O):.0f}", "the same, percent")
    add("atlas_below", sum(x[1] < 1 for x in I), "ATLAS exposures in eclipse below normal light"); add("atlas_out_below_pct", f"{100*sum(x[1] < 1 for x in O)/len(O):.0f}", "ATLAS exposures outside below normal light, percent"); add("atlas_in_nights", len({night(x[4], x[5]) for x in I}), "local nights with an ATLAS exposure in eclipse")
    add("depth", f"{d:.0f}", "ATLAS mean depth, percent"); add("depth_err", f"{e:.0f}", "its error"); add("atlas_error", f"{100*median(x[2] for x in v):.0f}", "typical (median) error of one ATLAS exposure, percent of normal light")
    for b in "co": q = [x for x in I if x[6] == b]; y = loss(q, k); add(f"depth_{b}", f"{y[0]:.0f}", f"mean depth in ATLAS filter {b}, percent ({len(q)} exposures)"); add(f"depth_{b}_err", f"{y[1]:.0f}", "its error")
    comp = {}
    for r in read("atlas_comparison_points.csv"): comp.setdefault(r["gaia_dr3"], []).append(r)
    add("comparison_stars", len(comp), "nearby stars measured on the same ATLAS images"); on = []
    for i, (g, q) in enumerate(comp.items(), 1):
        x, y, _ = atlas(q); add(f"comparison_{i}", "{:.0f} +- {:.0f}".format(*loss([z for z in x if abs(z[0]) < W/2], y)), f"mean loss of Gaia DR3 {g} during this star's eclipses, percent")
        near = {(z[6], round(z[4]*86400/5)+j) for z in x for j in (-1, 0, 1)}; times = {}; [times.setdefault(z[6], []).append(z[4]) for z in x]
        have = {z[4] for z in I if (z[6], round(z[4]*86400/5)) in near and min(abs(z[4]-u) for u in times[z[6]])*86400 < 5}; on.append(have); add(f"measured_{i}", sum(z[4] in have for z in low), f"of the star's {len(low)} ATLAS exposures below half light in eclipse, those on which Gaia DR3 {g} is measured too")
    both = [z for z in I if all(z[4] in h for h in on)]; y = loss(both, k); add("all_in", len(both), "ATLAS exposures in eclipse with all three comparison stars measured"); add("all_faint", sum(z[1] < .5 for z in both), "of these, below half light"); add("all_depth", f"{y[0]:.0f}", "mean depth of these, percent"); add("all_depth_err", f"{y[1]:.0f}", "its error")
    add("all_below", sum(z[1] < 1 for z in both), "of these, below normal light")
    other = [loss([x for x in v if abs((x[0]-f*PM+PM/2) % PM-PM/2) < W/2], k)+(f,) for f in PHASES if sum(abs((x[0]-f*PM+PM/2) % PM-PM/2) < W/2 for x in v) >= 5]; add("half_atlas", sum(abs(abs(x[0])-PM/2) < W/2 for x in v), "ATLAS exposures within half an eclipse width of half an orbit")
    add("other_phases", len(other), "other orbital phases tried, at least 5 ATLAS exposures each"); add("other_max", f"{max(other)[0]:.0f}", "largest mean ATLAS loss at any of them, percent"); add("other_max_err", f"{max(other)[1]:.0f}", "its error"); add("other_sigma", f"{max(x[0]/x[1] for x in other):.1f}", "largest loss at any of them in units of its error"); add("depth_sigma", f"{d/e:.0f}", "the loss in eclipse in units of its error")
    for name, z in (("even", 0), ("odd", 1)): y = loss([x for x in I if x[3] % 2 == z], k); add(f"depth_{name}", "{:.0f} +- {:.0f}".format(*y), f"mean ATLAS depth in every second eclipse ({name} cycles), percent")
    # our photometry on ZTF images: faint = below the normal level of its filter by at least twice the noise (scatter of the normal level, or the exposure's own error if that is larger)
    U = [r for r in read("ztf_image_points.csv") if r["used"] == "1"]; base = {}
    for r in U: r["f"], r["e"], r["m"] = float(r["flux_ujy"]), float(r["error_ujy"]), fold(float(r["bjd_tdb_mid"]))[0]
    for b in {r["filter"] for r in U}: q = [r for r in U if r["filter"] == b and "normal" in r["group"]]; m = median(r["f"] for r in q); base[b] = m, max(1.4826*median(abs(r["f"]-m) for r in q), median(r["e"] for r in q))
    low2 = lambda q: sum(base[r["filter"]][0]-r["f"] >= 2*max(base[r["filter"]][1], r["e"]) for r in q); light = lambda q: mean([r["f"]/base[r["filter"]][0] for r in q], [r["e"]/base[r["filter"]][0] for r in q])
    ecl = [r for r in U if r["group"] == "eclipse"]; Q = {"eclipse": [r for r in ecl if abs(r["m"]) < W/2], "beside": [r for r in ecl if abs(r["m"]) >= W/2], "control": [r for r in U if "control" in r["group"].split("+")]}
    for g, name in (("eclipse", "in eclipse"), ("beside", "just beside the eclipse"), ("control", "at a control time, a quarter of an orbit away")):
        q = Q[g]; add(f"image_{g}_faint", low2(q), f"our photometry on ZTF images: faint {name}"); add(f"image_{g}", len(q), f"usable ZTF images {name}")
        if q: x = light(q); add(f"image_{g}_light", f"{x[0]:.0f}", "their mean light, percent of normal"); add(f"image_{g}_light_err", f"{x[1]:.0f}", "its error")
    if Q["beside"]: add("beside_from", f"{min(abs(r['m']) for r in Q['beside']):.1f}", "minutes from mid-eclipse of the nearest of those just beside it"); add("beside_to", f"{max(abs(r['m']) for r in Q['beside']):.1f}", "and of the farthest")
    for b in "gri":
        q = [r for r in Q["eclipse"] if r["filter"] == b]
        if q: x = light(q); add(f"image_{b}", len(q), f"usable ZTF images in eclipse, filter {b}"); add(f"image_{b}_light", f"{x[0]:.0f}", "their mean light, percent of normal"); add(f"image_{b}_light_err", f"{x[1]:.0f}", "its error")
    q = [r for r in Q["eclipse"] if r["filter"] in "gr"]; x = light(q); add("image_gr", len(q), "usable ZTF images in eclipse, g and r together"); add("image_gr_light", f"{x[0]:.0f}", "their mean light, percent of normal"); add("image_gr_light_err", f"{x[1]:.0f}", "its error")
    # Gaia DR4: every transit against the median of all
    G = [(fold(float(r["bjd_tdb"]))[0], float(r["flux_e_per_s"]), float(r["error_e_per_s"])) for r in read("gaia_transits.csv")]; g0 = median(x[1] for x in G); q = [x for x in G if abs(x[0]) < W/2]; far = [x[1]/g0 for x in G if abs(x[0]) >= W/2]
    add("gaia_transits", len(G), "Gaia DR4 transits of the star"); add("gaia_in", len(q), "of these, within half an eclipse width of predicted mid-eclipse"); add("gaia_light", f"{100*q[0][1]/g0:.0f}", "light left in it, percent of the median"); add("gaia_min", f"{abs(q[0][0]):.1f}", "its distance from predicted mid-eclipse, minutes"); add("gaia_lowest_other", f"{100*min(far):.0f}", "the faintest other transit, percent"); add("gaia_scatter", f"{100*1.4826*median(abs(x-median(far)) for x in far):.0f}", "scatter of the other transits, percent"); add("gaia_light_err", f"{100*max(q[0][2]/g0, 1.4826*median(abs(x-median(far)) for x in far)):.0f}", "error of the light left: its own or the scatter of the other transits, whichever is larger")
    # PTF: in eclipse = the whole exposure inside half the width; normal = at least one width away
    V = [(fold(float(r["bjd_tdb_mid"]))[0], float(r["exposure_s"])/120, float(r["share_of_normal_light"]), float(r["error"]), r["date_utc"]) for r in read("ptf_images.csv")]; q = [x for x in V if abs(x[0])+x[1] < W/2]; c = [x[2] for x in V if abs(x[0]) >= W]
    add("ptf_in", len(q), "PTF images wholly inside a predicted eclipse"); add("ptf_light", f"{100*q[0][2]:.0f}", f"light left, {q[0][4]} UTC, percent of normal"); add("ptf_light_err", f"{100*q[0][3]:.0f}", "its error"); add("ptf_controls", len(c), "PTF images at least one eclipse width away"); add("ptf_low", f"{100*min(c):.0f}", "the faintest of them, percent"); add("ptf_high", f"{100*max(c):.0f}", "the brightest")
    # the ATLAS test on ordinary white dwarfs: 95% limit when none is confirmed
    r = {x["what"]: int(x["stars"]) for x in read("atlas_false_alarm_test.csv")}; add("null_tested", r["tested by ATLAS"], "ordinary white dwarfs that ATLAS could test"); add("null_confirmed", r["confirmed"], "of these, confirmed"); add("null_short", r["of these, search window of 3 minutes or less"], "of the tested, with a search window of 3 minutes or less, as this star has"); assert r["confirmed"] == 0; add("null_limit", f"{100*(1-.05**(1/r['of these, search window of 3 minutes or less'])):.1f}", "95% limit on false detections per star with so short a window, percent")
    # distance, and the light of a companion of each type against the infrared and the red end of the spectrum; distance error and scatter within the type left free
    plx = float(S["parallax_mas"])-float(S["parallax_bias_mas"]); far10 = 5*math.log10(100/plx); spread = 5/math.log(10)*float(S["parallax_err_mas"])/plx; add("distance", f"{1000/plx:.0f}", "distance from the Gaia DR4 parallax, parsecs")
    ZERO = {"J": 1594., "H": 1024., "K": 666.7, "W1": 309.54}; L = {r["band"]: (float(r["measured_ujy"]), float(r["error_ujy"]), float(r["lone_white_dwarf_ujy"])) for r in read("companion_light.csv")}; chi = {}
    for b in ZERO: add(f"light_{b}", f"{L[b][0]:.1f}", f"measured in {b}, microjansky"); add(f"light_{b}_err", f"{L[b][1]:.1f}", "its error"); add(f"white_dwarf_{b}", f"{L[b][2]:.1f}", "a lone white dwarf there")
    for r in read("companion_types.csv"):
        M = dict(zip(ZERO, (float(r[k]) for k in ("M_J", "M_H", "M_Ks", "M_W1")))); s2 = spread**2+max(.25, float(r["scatter_mag"]))**2; f = lambda b, d: ZERO[b]*1e6*10**(-.4*(M[b]+far10+d)); best = 9e9
        for i in range(190): d = -.8+.02*i; best = min(best, d*d/s2+sum(((L[b][0]-L[b][2]-f(b, d))/L[b][1])**2 for b in ZERO)+((3631e6*10**(-.4*(float(r["M_y_ab"])+far10+d))/L["y"][2]-float(r["red_end_share"]))/float(r["red_end_error"]))**2)
        chi[r["type"]] = best
        if r["type"] == "M9": add("M9_J", f"{f('J', 0):.0f}", "what an M9 dwarf at that distance would add in J, microjansky"); add("M9_K", f"{f('K', 0):.0f}", "and in K")
    low = min(chi.values())
    for k, x in chi.items(): add(f"type_{k}", f"{math.sqrt(x-low):.1f}", f"companion of type {k}: worse than the best type by, sigma")
    # Keck: 22 pairs of exposures. blue = zero point - K1 sin + 1.25 x, red = zero point - K1 sin + x, slit offset = x + constant, where x is the place of the star in the slit; sin averaged over the exposure, period and phase from star.csv.
    # x is random with spread s; each arm may scatter more than its errors (jb, jr); K1 is the mean over all s, jb, jr, weighted by likelihood. Phase left free: a cosine term is added.
    KV = read("keck_velocities.csv"); num = lambda r, k: float(r[k]); wave = lambda r, a, g: g(2*math.pi*(num(r, "bjd_tdb_"+a)-T0)/P)*math.sin(math.pi*num(r, f"exposure_{a}_s")/86400/P)/(math.pi*num(r, f"exposure_{a}_s")/86400/P)
    rows = [((-wave(r, "blue", math.sin), -wave(r, "red", math.sin), 0.), (-wave(r, "blue", math.cos), -wave(r, "red", math.cos), 0.)) for r in KV]; obs = [((num(r, "velocity_blue_km_s"), num(r, "velocity_red_km_s"), num(r, "slit_offset_km_s")), (num(r, "error_blue"), num(r, "error_red"), num(r, "slit_offset_error"))) for r in KV]
    UNIT = ((1., 0., 0.), (0., 1., 0.), (0., 0., 1.)); SLIT = (1.25, 1., 1.)
    def solve(M, b):      # Gauss: solution, inverse, log determinant
        n = len(M); M = [list(M[i])+[b[i]]+[float(i == j) for j in range(n)] for i in range(n)]; ld = 0
        for i in range(n):
            p = M[i][i]; ld += math.log(p); M[i] = [x/p for x in M[i]]
            for j in range(n):
                if j != i: q = M[j][i]; M[j] = [x-q*y for x, y in zip(M[j], M[i])]
        return [m[n] for m in M], [m[n+1:] for m in M], ld
    def weights(s, jb, jr):      # inverse covariance of every pair, and its log determinant
        out = []
        for _, (a, b, c) in obs: d = (1/(a*a+jb*jb), 1/(b*b+jr*jr), 1/(c*c)); h = 1+s*s*sum(x*x*y for x, y in zip(SLIT, d)); out.append(([[(d[i] if i == j else 0)-s*s*d[i]*SLIT[i]*d[j]*SLIT[j]/h for j in range(3)] for i in range(3)], sum(map(math.log, d))-math.log(h)))
        return out
    def orbit_fit(Wt, order=None, free=False):
        A = [[0.]*(5 if free else 4) for _ in range(5 if free else 4)]; B = [0.]*len(A); yy = 0
        for i, (w, _) in enumerate(Wt):
            t = rows[order[i] if order else i]; col = t[:2 if free else 1]+UNIT; y = obs[i][0]; wy = [sum(w[a][b]*y[b] for b in range(3)) for a in range(3)]; yy += sum(a*b for a, b in zip(y, wy))
            for a, u in enumerate(col):
                B[a] += sum(p*q for p, q in zip(u, wy)); wu = [sum(w[k][l]*u[l] for l in range(3)) for k in range(3)]
                for b in range(a, len(col)): x = sum(p*q for p, q in zip(col[b], wu)); A[a][b] += x; A[b][a] = A[a][b]
        p, C, ld = solve(A, B); chi = yy-sum(a*b for a, b in zip(p, B)); return p, C, chi, .5*sum(w[1] for w in Wt)-.5*ld-.5*chi
    GRID = (0, 3, 6, 10, 15, 20, 27, 35, 45, 60, 80), (0, 3, 6, 9, 13, 18, 25, 35), (0, 10, 20, 35, 55); step = lambda g, i: (g[min(i+1, len(g)-1)]-g[max(i-1, 0)])/(min(i+1, len(g)-1)-max(i-1, 0))
    F = [(orbit_fit(weights(s, jb, jr)), step(GRID[0], a)*step(GRID[1], b)*step(GRID[2], c), (s, jb, jr)) for a, s in enumerate(GRID[0]) for b, jb in enumerate(GRID[1]) for c, jr in enumerate(GRID[2])]; best = max(f[0][3] for f in F); w = [g*math.exp(f[3]-best) for f, g, _ in F]; k1 = sum(a*f[0][0] for a, (f, _, _) in zip(w, F))/sum(w); ek = math.sqrt(sum(a*(f[1][0][0]+(f[0][0]-k1)**2) for a, (f, _, _) in zip(w, F))/sum(w))
    KW = {r["way_of_measuring"]: r for r in read("keck_versions.csv")}; q = [num(r, "amplitude_km_s") for r in KW.values() if r["counts_for_systematic_error"] == "yes"]; sy = (max(q)-min(q))/2; tot = math.hypot(ek, sy)
    add("keck_pairs", len(KV), "pairs of Keck exposures, one blue and one red"); add("keck_orbits", f"{(num(KV[-1], 'bjd_tdb_blue')-num(KV[0], 'bjd_tdb_blue')+num(KV[0], 'exposure_blue_s')/86400)/P:.1f}", "orbits they span"); add("k1", f"{k1:.0f}", "velocity amplitude of the white dwarf from the Keck spectra, km/s"); add("k1_err", f"{ek:.0f}", "its statistical error"); add("k1_sys", f"{sy:.0f}", "its systematic error: half the range of keck_versions.csv, ways that use all blue lines")
    add("k1_exact", f"{k1:.1f}", "the amplitude with one more digit"); add("k1_err_exact", f"{ek:.1f}", "its statistical error"); add("k1_sys_exact", f"{sy:.1f}", "its systematic error"); add("k1_total", f"{tot:.1f}", "both errors together"); add("k1_snr", f"{k1/ek:.0f}", "amplitude in units of the statistical error")
    top = max(F, key=lambda f: f[0][3])[2]; Wt = weights(*top); p, C, chi, _ = orbit_fit(Wt, free=True); amp = math.hypot(p[0], p[1]); add("k1_phase", f"{abs(math.atan2(p[1], p[0]))/2/math.pi*PM:.0f}", "phase left free: distance of its eclipse from the one ZTF predicts, minutes"); add("k1_phase_err", f"{math.sqrt(C[1][1])/amp/2/math.pi*PM:.0f}", "its error"); add("k1_free", f"{amp:.0f}", "amplitude with the phase left free, km/s")
    rnd = random.Random(836); mix = []
    for _ in range(10000): o = list(range(len(KV))); rnd.shuffle(o); mix.append(o)
    # orders at random: only the normal equation of K1 changes, so it is solved with the three zero points taken out
    U = [[[sum(w[i][j]*rows[a][0][j] for j in range(3)) for i in range(3)] for a in range(len(KV))] for w, _ in Wt]; S0 = [[sum(w[i][j] for w, _ in Wt) for j in range(3)] for i in range(3)]; yw = [[sum(w[i][j]*obs[n][0][j] for j in range(3)) for i in range(3)] for n, (w, _) in enumerate(Wt)]; y0 = [sum(v[i] for v in yw) for i in range(3)]; mean_y, inv, _ = solve(S0, y0); big = 0
    quad = [[sum(rows[a][0][i]*U[n][a][i] for i in range(3)) for a in range(len(KV))] for n in range(len(KV))]; dot = [[sum(rows[a][0][i]*yw[n][i] for i in range(3)) for a in range(len(KV))] for n in range(len(KV))]
    for o in mix: g = [sum(U[n][a][i] for n, a in enumerate(o)) for i in range(3)]; big = max(big, abs((sum(dot[n][a] for n, a in enumerate(o))-sum(g[i]*mean_y[i] for i in range(3)))/(sum(quad[n][a] for n, a in enumerate(o))-sum(g[i]*inv[i][j]*g[j] for i in range(3) for j in range(3)))))
    add("k1_shuffled", f"{big:.0f}", "largest amplitude in 10,000 random orders of the exposures, km/s")
    q = [num(r, "amplitude_km_s") for k, r in KW.items() if k.startswith("H")]; add("k1_line_low", f"{min(q):.0f}", "lowest amplitude of a single line or pair of lines, blue arm, km/s"); add("k1_line_high", f"{max(q):.0f}", "highest"); add("k1_red", KW["red arm alone (H alpha)"]["amplitude_km_s"], "red arm alone, km/s"); add("k1_red_err", KW["red arm alone (H alpha)"]["error"], "its error")
    # companion's mass: Kepler, circular orbit; white dwarf's mass, amplitude (both errors) with normal errors
    M1, E1, SI = float(S["wd_mass_used_msun"]), float(S["wd_mass_err_msun"]), math.sin(math.radians(float(S["inclination_deg"]))); speed = lambda m2, m1=M1: (2*math.pi*1.3271244e20/(P*86400))**(1/3)*m2*SI/(m1+m2)**(2/3)/1000
    # the second, independent analysis of the same spectra: blue arm, one zero point
    B2 = read("keck_velocities_second.csv"); x = [-math.sin(2*math.pi*(num(r, "bjd_tdb_mid")-T0)/P)*math.sin(math.pi*num(r, "exposure_s")/86400/P)/(math.pi*num(r, "exposure_s")/86400/P) for r in B2]; y = [num(r, "velocity_km_s") for r in B2]; g = [num(r, "error")**-2 for r in B2]; mx, my = (sum(p*q for p, q in zip(g, u))/sum(g) for u in (x, y)); sxx = sum(p*(q-mx)**2 for p, q in zip(g, x))
    kb, eb = sum(p*(q-mx)*(r-my) for p, q, r in zip(g, x, y))/sxx, sxx**-.5; yb = next(num(r, "systematic_error") for r in KW.values() if r["systematic_error"]); add("second_k1", f"{kb:.0f}", "velocity amplitude from the second analysis of the same spectra, km/s"); add("second_k1_err", f"{eb:.0f}", "its statistical error"); add("second_k1_sys", f"{yb:.0f}", "its systematic error, keck_versions.csv"); add("second_k1_sys_exact", f"{yb:.1f}", "its systematic error with one more digit"); add("second_k1_exact", f"{kb:.1f}", "the amplitude with one more digit"); add("second_k1_err_exact", f"{eb:.1f}", "its statistical error")
    z = [i/20 for i in range(-66, 101)]; gz = [math.exp(-.5*x*x) for x in z]
    def below(m, k, e): return sum(g*.5*math.erfc((k-speed(m, M1+E1*x))/e/math.sqrt(2)) for g, x in zip(gz, z))/sum(gz)
    def mass_at(share, k, e):
        lo, hi = 1e-4, .5
        for _ in range(50): mid = (lo+hi)/2; lo, hi = (mid, hi) if below(mid, k, e) < share else (lo, mid)
        return lo
    m2 = mass_at(.5, k1, tot); totb = math.hypot(eb, yb); mb = mass_at(.5, kb, totb); lows, highs, share = [], [], []
    for n, m, k, e, name in (("", m2, k1, tot, "first analysis"), ("second_", mb, kb, totb, "second analysis")):
        lows.append(mass_at(.025, k, e)); highs.append(mass_at(.975, k, e)); share.append(100*(1-below(.072, k, e))); add(n+"m2", f"{m:.3f}", f"mass of the companion, solar masses, {name}"); add(n+"m2_low", f"{lows[-1]:.3f}", "95% range, from"); add(n+"m2_high", f"{highs[-1]:.3f}", "to"); add(n+"limit_share", f"{share[-1]:.1f}", f"probability of 0.072 solar masses or more from the velocities of the {name}, white dwarf's mass uncertain, percent"); add(n+"star_share", f"{100*(1-below(.075, k, e)):.1f}", "the same for 0.075 solar masses")
    # both analyses together: mean of the two amplitudes to the nearest 5, the larger errors, the outer ends of the two ranges
    add("both_exact", f"{(k1+kb)/2:.1f}", "mean of the two amplitudes, km/s"); add("both_total", f"{max(tot, totb):.1f}", "the larger of the two total errors, km/s"); add("both_k1", 5*round((k1+kb)/10), "both analyses: velocity amplitude, km/s, to the nearest 5"); add("both_err", f"{max(ek, eb):.0f}", "larger statistical error"); add("both_sys", f"{max(sy, yb):.0f}", "larger systematic error"); add("both_m2", f"{(m2+mb)/2:.2f}", "both analyses: mass of the companion, solar masses"); add("both_low", f"{min(lows):.3f}", "lower end of the two 95% ranges"); add("both_high", f"{max(highs):.3f}", "upper end"); add("both_jup", f"{round((m2+mb)/2*1047.57, -1):.0f}", "in Jupiter masses, to the nearest 10")
    add("share_low", f"{min(share):.0f}", "probability of 0.072 solar masses or more, percent, from"); add("share_high", f"{max(share):.0f}", "to"); add("star_speed", f"{speed(.075):.0f}", "amplitude a star of 0.075 solar masses would cause, km/s"); add("limit_speed", f"{speed(.072):.0f}", "amplitude for 0.072 solar masses, km/s")
    q = {k: r for k, r in KW.items() if k.startswith("second")}; add("second_long", "{amplitude_km_s} +- {error}".format(**q["second analysis: H beta, H gamma and H delta"]), "second analysis, the three long-wavelength Balmer lines, km/s"); add("second_short", "{amplitude_km_s} +- {error}".format(**q["second analysis: H epsilon, H8 and H9"]), "and the three short-wavelength ones")
    mean2 = lambda names: (sum(num(KW[n], "amplitude_km_s")/num(KW[n], "error")**2 for n in names)/sum(num(KW[n], "error")**-2 for n in names), sum(num(KW[n], "error")**-2 for n in names)**-.5); ll, ss = mean2(("H beta alone", "H gamma alone", "H delta alone")), mean2(("H epsilon alone", "H8 and H9 alone")); add("long_k1", f"{ll[0]:.0f}", "first analysis, H beta, H gamma and H delta, km/s"); add("long_k1_err", f"{ll[1]:.0f}", "its error"); add("short_k1", f"{ss[0]:.0f}", "first analysis, H epsilon, H8 and H9, km/s"); add("short_k1_err", f"{ss[1]:.0f}", "its error"); add("lines_sigma", f"{(ss[0]-ll[0])/math.hypot(ll[1], ss[1]):.1f}", "difference of the two, sigma"); add("short_m2", f"{mass_at(.5, ss[0], ss[1]):.3f}", "mass of the companion from the short-wavelength lines alone, solar masses")
    add("wd_speed", f"{round(speed(.16, .60), -1):.0f}", "amplitude a second white dwarf of 0.16 solar masses would cause if the main one has 0.60, km/s, to the nearest 10"); add("wd_speed_used", f"{speed(.16):.0f}", "the same for the white dwarf's mass used here"); add("donor_speed", f"{speed(.013, .40):.0f}", "amplitude a body of 0.013 solar masses (13 Jupiter masses) would cause if the white dwarf has 0.40, km/s")
    # DESI: amplitude from two exposures, phase of the eclipses
    q = [(-sum(math.sin(2*math.pi*((float(r["bjd_tdb_mid"])+(k-9.5)/20*float(r["exposure_s"])/86400-T0)/P)) for k in range(20))/20, float(r["velocity_km_s"]), float(r["error_km_s"])) for r in read("desi_velocities.csv")]; d = q[1][0]-q[0][0]; e = math.hypot(q[0][2], q[1][2])
    add("desi_step", f"{q[1][1]-q[0][1]:.0f}", "difference of the two DESI velocities, km/s"); add("desi_step_err", f"{e:.0f}", "its error"); add("desi_expected", f"{k1*d:.0f}", "difference the Keck orbit predicts, km/s"); add("desi_k1", f"{(q[1][1]-q[0][1])/d:.0f}", "velocity amplitude from the two DESI exposures alone, km/s"); add("desi_k1_err", f"{e/abs(d):.0f}", "its error")
    # geometry: separation, Roche lobe (Eggleton 1983), and a central pass of a companion of 0.09 solar radii
    orbit = lambda m: 4.208*m**(1/3)*P**(2/3); lobe = lambda m2: orbit(M1+m2)*.49*(m2/M1)**(2/3)/(.6*(m2/M1)**(2/3)+math.log(1+(m2/M1)**(1/3))); add("separation", f"{orbit(M1+m2):.2f}", "distance between the two, solar radii"); add("lobe", f"{lobe(m2):.3f}", "radius of the companion's Roche lobe, solar radii")
    for m in (.03, .04, .05, .06, .07): add(f"lobe_{m}", f"{lobe(m):.3f}", f"radius of the Roche lobe of a companion of {m} solar masses, solar radii")
    add("central", f"{2*(.09-float(S['wd_radius_rsun']))/(2*math.pi*orbit(M1+m2)/PM):.0f}", "a companion of 0.09 solar radii passing centrally would hide the white dwarf completely for, minutes")
    # all measured neighbours fading out together, in the worst filter: what share of the light would be lost
    N = read("neighbours.csv"); add("neighbours", len(N), "measured sources within 8 arcsec")
    if N: s = [sum(float(r[f"share_{b}"])/(1-float(r[f"share_{b}"])) for r in N) for b in "grico"]; add("neighbours_joint", f"{100*max(x/(1+x) for x in s):.0f}", "dip if they all vanished together, percent, 3 sigma worst case, worst filter")
    return out


if __name__ == "__main__":
    quoted = [(r["key"], r["value"]) for r in read("numbers.csv")]; now = numbers(); bad = [x for x in now if (x[0], x[1]) not in quoted]; print(S["name"], "period", S["period_h"], "h, width", S["width_min"], "min, mid-eclipse", S["mid_eclipse_bjd_tdb"])
    for key, value, what in now: print(f"  {key:22s} {value:>15s}   {what}")
    print("all", len(now), "numbers match numbers.csv" if not bad and len(quoted) == len(now) else f"numbers: MISMATCH {bad}"); sys.exit(bool(bad) or len(quoted) != len(now))
