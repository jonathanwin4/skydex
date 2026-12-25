"""Recounts the numbers quoted in this entry from the files in this folder and compares them with numbers.csv. Standard library only.   python3 verify.py

star.csv: position, period, mid-eclipse time and eclipse width. The last three are our fit of the ZTF light curve alone; ATLAS played no part. They are inputs here.
search_period_d and search_t0_hmjd fold the ZTF points; centre_min is the middle of the eclipse on that scale, in minutes.
ztf_points.csv: ZTF DR23 detections (D, magnitude minus the band median) and usable exposures with no detection (M), whose 50% detection limit is at least
0.5 mag below the star (limit minus the band median). Mid-exposure, as heliocentric MJD and as BJD_TDB. The plot folds both surveys with the published ephemeris.
atlas_points.csv: the star as we measured it on public ATLAS images (mid-exposure BJD_TDB, site, flux and error in microjansky, filter c or o).
atlas_comparison_points.csv: three nearby stars on the same images. ztf_image_points.csv: the star as we measured it on ZTF's own images.
minutes_from_predicted_mid_eclipse in ztf_alerts.csv and ztf_image_points.csv counts from the search ephemeris, not from the published one: up to 0.25 min apart.

In eclipse = within half the eclipse width of predicted mid-eclipse; outside = beyond 1.5 widths. Normal light = median flux outside, per filter.
ATLAS exposure below half light = flux under half the normal light. Depth = 1 - weighted mean flux in eclipse / normal light; its error is scaled to the scatter outside.
ZTF light curve: faint or missing = no detection, or at least 0.5 mag and three times the error below the band median.
Nights go by the local date at the telescope, evening to morning. Exposures with the same local date count as one night, also at two sites."""
import csv, math, sys
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median
H = Path(__file__).parent; read = lambda n: list(csv.DictReader((H/n).open(encoding="utf-8"))) if (H/n).exists() else []
S = read("star.csv")[0]; WIDTH = float(S["width_min"]); month = lambda mjd: (datetime(1858, 11, 17)+timedelta(days=mjd)).strftime("%B %Y")
SITE = {"Mauna Loa": -155.576, "Haleakala": -156.257, "Sutherland": 20.8105, "El Sauce": -70.765, "Palomar": -116.865}      # longitude east, degrees
night = lambda mjd, site: math.floor(mjd+.5+SITE[site]/360)      # changes at local noon
PHASES = [k/100 for k in range(7, 94, 2) if not (21 < k < 29 or 43 < k < 57 or 71 < k < 79)]      # 32 phases, away from the eclipse, half an orbit and the quarters


def atlas(points):
    """(minutes from predicted mid-eclipse, share of normal light, error, cycle, time, site) of every ATLAS exposure, and how far the scatter outside eclipse exceeds the errors"""
    P, T = float(S["period_h"])/24, float(S["mid_eclipse_bjd_tdb"]); v = []
    for r in points: t = float(r["bjd_tdb_mid"]); n = round((t-T)/P); v.append(((t-T-n*P)*1440, float(r["flux_ujy"]), float(r["err_ujy"]), n, t, r["band"], r.get("site")))
    level = {b: median(x[1] for x in v if x[5] == b and abs(x[0]) > 1.5*WIDTH) for b in {x[5] for x in v}}; v = [(m, f/level[b], e/level[b], n, t, site) for m, f, e, n, t, b, site in v]
    pull = [(x[1]-1)/x[2] for x in v if abs(x[0]) > 1.5*WIDTH]; return v, max(1, 1.4826*median(abs(p-median(pull)) for p in pull))


def loss(q, k): w = [x[2]**-2 for x in q]; return 100*(1-sum(x[1]*z for x, z in zip(q, w))/sum(w)), 100*k/math.sqrt(sum(w))


def numbers():
    out = []; add = lambda key, value, what: out.append((key, str(value), what)); W = WIDTH
    # ZTF light curve
    P, T0, C = float(S["search_period_d"]), float(S["search_t0_hmjd"]), float(S["centre_min"]); Z = read("ztf_points.csv"); inside, away, half = [], [], []
    for r in Z:
        x = (float(r["hmjd_mid"])-T0)/P; n = round(x); m = (x-n)*P*1440-C; faint = r["kind"] == "M" or (float(r["dmag"]) >= .5 and float(r["dmag"]) >= 3*float(r["err"]))
        if abs(m) < W/2: inside.append((faint, night(float(r["hmjd_mid"]), "Palomar")))
        elif abs(m) > 1.5*W: away.append(faint)
        half += [(f, faint) for f in (.25, .5, .75) if abs(m % (P*1440)-f*P*1440) < W/2]
    t = [float(r["hmjd_mid"]) for r in Z]; add("ztf_first", month(min(t)), "first ZTF exposure searched"); add("ztf_last", month(max(t)), "last ZTF exposure searched")
    add("ztf_faint", sum(v[0] for v in inside), "ZTF light curve: faint or missing in eclipse"); add("ztf_in", len(inside), "ZTF light curve: usable exposures in eclipse"); add("ztf_nights", len({v[1] for v in inside if v[0]}), "local nights with the star faint or missing in eclipse")
    add("ztf_out_faint", sum(away), "ZTF light curve: faint or missing outside"); add("ztf_out", f"{len(away):,}", "ZTF light curve: usable exposures outside")
    [(add(k+"_ztf_faint", sum(b for a, b in half if a == f), f"ZTF light curve: faint or missing within half an eclipse width of phase {f}"), add(k+"_ztf", sum(a == f for a, b in half), "ZTF light curve: usable exposures there")) for k, f in (("quarter", .25), ("half", .5), ("three_quarters", .75))]
    # later ZTF alerts
    cyc = {}
    for r in read("ztf_alerts.csv"):
        if r["after_searched_data"] == "1" and r["sign"] == "-1": cyc.setdefault(r["cycle"], []).append(abs(float(r["minutes_from_predicted_mid_eclipse"])))
    add("later_cycles", len(cyc), "cycles with ZTF alerts of a fading star after the searched data"); add("later_on_time", sum(min(v) <= float(S["alert_window_half_width_min"]) for v in cyc.values()), "of these, inside the eclipse window of the search")
    # ATLAS
    A = read("atlas_points.csv"); v, k = atlas(A); I = [x for x in v if abs(x[0]) < W/2]; O = [x for x in v if abs(x[0]) > 1.5*W]; low = [x for x in I if x[1] < .5]; olow = sum(x[1] < .5 for x in O); d, e = loss(I, k)
    add("atlas_n", f"{len(v):,}", "ATLAS exposures measured"); add("atlas_first", month(min(x[4] for x in v)-2400000.5), "first ATLAS exposure"); add("atlas_last", month(max(x[4] for x in v)-2400000.5), "last ATLAS exposure")
    add("atlas_faint", len(low), "ATLAS exposures in eclipse below half light"); add("atlas_in", len(I), "ATLAS exposures in eclipse"); add("atlas_nights", len({night(x[4]-2400000.5, x[5]) for x in low}), "local nights of those below half light")
    add("atlas_out_faint", olow, "ATLAS exposures outside below half light"); add("atlas_out", len(O), "ATLAS exposures outside"); add("atlas_out_pct", f"{100*olow/len(O):.0f}", "the same, percent")
    add("depth", f"{d:.0f}", "ATLAS mean depth, percent"); add("depth_err", f"{e:.0f}", "its error"); add("atlas_error", f"{100*median(x[2] for x in v):.0f}", "typical (median) error of one ATLAS exposure, percent of normal light")
    comp = {}
    for r in read("atlas_comparison_points.csv"): comp.setdefault(r["gaia_dr3"], []).append(r)
    add("comparison_stars", len(comp), "nearby stars measured on the same ATLAS images")
    for i, (g, q) in enumerate(comp.items(), 1): x, y = atlas(q); add(f"comparison_{i}", "{:.0f} +- {:.0f}".format(*loss([z for z in x if abs(z[0]) < W/2], y)), f"mean loss of Gaia DR3 {g} during this star's eclipses, percent")
    Pm = float(S["period_h"])*60; other = [loss([x for x in v if abs((x[0]-f*Pm+Pm/2) % Pm-Pm/2) < W/2], k) for f in PHASES]; add("half_atlas", sum(abs(abs(x[0])-Pm/2) < W/2 for x in v), "ATLAS exposures within half an eclipse width of half an orbit"); add("other_phases", len(PHASES), "other orbital phases tried"); add("other_max", "{:.0f}".format(max(other)[0]), "largest mean ATLAS loss at any of them, percent"); add("other_max_err", "{:.0f}".format(max(other)[1]), "its error")
    # our photometry on ZTF images: faint = below the normal level of its filter by at least twice the noise (scatter of the normal level, or the exposure's own error if that is larger)
    U = [r for r in read("ztf_image_points.csv") if r["used"] == "1"]; base = {}
    for r in U: r["f"], r["e"] = float(r["flux_ujy"]), float(r["error_ujy"])
    for b in {r["filter"] for r in U}: q = [r for r in U if r["filter"] == b and "normal" in r["group"]]; m = median(r["f"] for r in q); base[b] = m, max(1.4826*median(abs(r["f"]-m) for r in q), median(r["e"] for r in q))
    for g, name in (("eclipse", "during predicted eclipses"), ("control", "at the control time, a quarter of an orbit away")):
        q = [r for r in U if g in r["group"].split("+")]; x = [r["f"]/base[r["filter"]][0] for r in q]; m = sum(x)/len(x)
        add(f"image_{g}_faint", sum(base[r["filter"]][0]-r["f"] >= 2*max(base[r["filter"]][1], r["e"]) for r in q), f"our photometry on ZTF images: faint {name}"); add(f"image_{g}", len(q), f"usable ZTF images {name}")
        add(f"image_{g}_light", f"{100*m+0:.1f}", "their mean light, percent of normal"); add(f"image_{g}_light_err", f"{100*max(math.sqrt(sum((u-m)**2 for u in x)/(len(x)-1)/len(x)), math.sqrt(sum((r['e']/base[r['filter']][0])**2 for r in q))/len(q)):.1f}", "its error: from the scatter or from the errors of the exposures, whichever is larger")
    # search ephemeris (minutes column of the two ZTF files) against the published one
    PD, TB = float(S["period_h"])/24, float(S["mid_eclipse_bjd_tdb"]); D = []
    for r in read("ztf_image_points.csv"): x = (float(r["bjd_tdb_mid"])-TB)/PD; D.append((float(r["bjd_tdb_mid"]), float(r["minutes_from_predicted_mid_eclipse"])-(x-round(x))*PD*1440))
    D += [(t, D[0][1]+(t-D[0][0])*(PD-P)/PD*1440) for t in (float(r["mjd_utc_start"])+2400000.5 for r in read("ztf_alerts.csv"))]; add("offset_max", f"{max(abs(d) for _, d in D):.2f}", "largest difference between the two ephemerides in those files, minutes")
    # brightness opposite the eclipse against just beside it, ZTF detections only
    for b in "gri":
        near, far = [], []
        for r in Z:
            if r["band"] != b or r["kind"] != "D": continue
            f = abs(((float(r["hmjd_mid"])-T0)/P-C/1440/P+.5) % 1-.5); w = 1/(float(r["err"])**2+.02**2)
            if .7*W/(P*1440)+.01 < f < .17: near.append((float(r["dmag"]), w))
            elif f > .33: far.append((float(r["dmag"]), w))
        if min(len(near), len(far)) >= 20:
            m = [sum(x*w for x, w in q)/sum(w for _, w in q) for q in (near, far)]; s = [math.sqrt(sum(w*w*(x-c)**2 for x, w in q))/sum(w for _, w in q) for q, c in ((near, m[0]), (far, m[1]))]
            add(f"opposite_{b}", f"{m[0]-m[1]:.3f}", f"brighter opposite the eclipse than beside it in {b}, mag"); add(f"opposite_{b}_err", f"{math.hypot(*s):.3f}", "its error")
    # smallest companion that can hide the white dwarf for the short end of the width: central eclipse, white dwarf of the lower or upper mass in star.csv, companion of 0.03 to 0.30
    M, M2 = float(S["wd_mass_used_msun"]), float(S["wd_mass_upper_msun"]); size = [math.pi*4.208*(a+b)**(1/3)*P**(2/3)*float(S["width_low95_min"])/(P*1440) for a in (M, M2) for b in (.03, .3)]
    add("radius_low", f"{min(size):.2f}", "smallest companion radius, solar radii"); add("radius_high", f"{max(size):.2f}", "the same for the heaviest pair")
    add("G_abs", f"{float(S['G'])+5*math.log10(float(S['parallax_mas'])/100):.1f}", "absolute G magnitude from the Gaia parallax, not corrected for dust"); add("bp_rp", f"{float(S['gaia_bp_rp']):.2f}", "Gaia BP-RP colour, not corrected for dust")
    # the same eclipses in the ZTF catalogue of eclipsing white dwarfs, public site, data file of 2026-04-02
    PC, TC = 0.119519497588199, 2458888.09971465; T1 = float(S["mid_eclipse_bjd_tdb"]); n = round((T1-TC)/PC); add("catalogue_period_diff", f"{(PC-float(S['period_h'])/24)*86400:+.4f}", "catalogue period minus ours, seconds"); add("catalogue_time_diff", f"{(TC+n*PC-T1)*1440:+.2f}", "catalogue eclipse time minus ours at our mid-eclipse, minutes; half a ZTF exposure is 0.25")
    # colours: extra light over a lone white dwarf fitted to the Pan-STARRS g and r magnitudes
    K = {r["band"]: r for r in read("colour_check.csv")}
    for b, r in K.items():
        add(f"extra_{b}", f"{100*float(r['excess_fraction']):.0f}", f"extra light in {b}, percent of a lone white dwarf"); add(f"extra_{b}_err", f"{100*float(r['excess_error']):.0f}", "its error")
        if r["excess_from_an_M9_dwarf"]: add(f"M9_{b}", f"{100*float(r['excess_from_an_M9_dwarf']):.0f}", f"what an M9 dwarf would add in {b}, percent")
    if "W1" in K:      # an M9 dwarf's share goes with the square of the distance, so the parallax error counts twice
        p, dp = float(S["parallax_mas"]), float(S["parallax_err_mas"]); a, b = (100*float(K["W1"]["excess_from_an_M9_dwarf"])*((p+k*dp)/p)**2 for k in (-1, 1)); add("M9_W1_low", f"{round(a, -1):.0f}", "the same for W1 with the parallax one error smaller, to the nearest 10"); add("M9_W1_high", f"{round(b, -1):.0f}", "and one error larger")
    if (H/"decam_image.md").exists():
        for b in ("J_mko", "Ks"): r = K[b]; x = float(r["excess_fraction"]); add(f"left_{b}", f"{float(r['lone_white_dwarf_magnitude'])-2.5*math.log10(x):.1f}", f"{b} magnitude left after subtracting the lone white dwarf"); add(f"left_{b}_err", f"{1.0857*float(r['excess_error'])/x:.1f}", "its error")
    # all measured neighbours fading out together, in the worst filter: what share of the light would be lost
    N = read("neighbours.csv"); add("neighbours", len(N), "measured sources within 8 arcsec")
    if N: s = [sum(float(r[f"share_{b}"])/(1-float(r[f"share_{b}"])) for r in N) for b in "grico"]; add("neighbours_joint", f"{100*max(x/(1+x) for x in s):.0f}", "dip if they all vanished together, percent, 3 sigma worst case, worst filter")
    return out


if __name__ == "__main__":
    quoted = [(r["key"], r["value"]) for r in read("numbers.csv")]; now = numbers(); bad = [x for x in now if (x[0], x[1]) not in quoted]; print(S["name"], "period", S["period_h"], "h, width", S["width_min"], "min, mid-eclipse", S["mid_eclipse_bjd_tdb"])
    for key, value, what in now: print(f"  {key:22s} {value:>15s}   {what}")
    print("all", len(now), "numbers match numbers.csv" if not bad and len(quoted) == len(now) else f"numbers: MISMATCH {bad}"); sys.exit(bool(bad) or len(quoted) != len(now))
