#!/usr/bin/env python3
"""Offline check of every number in findings/tic-149628034-01.md and its details.md, from the small frozen files next to
this script.

Needs only Python 3 and numpy. Run from the repository root:
    python3 findings/code/tic-149628034-01/verify.py
What it does:
  1. Derived values. summary.json holds every input value with its source (the independent review's result files or
     text, our own result files, or a frozen file here) and, for derived values, the operation (a sum, a ratio, a
     percentage, a range over cases, exp(-x/2), a number read out of a quoted sentence, ...). Each operation is
     re-implemented here and recomputed. "mul" of two literals marks a round number we wrote (a confidence level, a
     threshold, a count we state).
  2. Every number in the text. Each number written in the entry (and in details.md) is listed in summary.json with the
     value and format that produce it; each is re-formatted and compared. Then the text is scanned: every numeric token
     must be one of those, or part of a catalogue identifier, a date, a year, or a label such as "DR4" or "S87".
  3. Data and physics. From the frozen files: the clean box depth of each of seven reductions and the early and late
     sector depths (pertransit.csv); the Gaia DR4 epoch radial velocities (gaia_epoch_rv.csv) refitted at the transit
     period and phase, giving the sign-safe K limits and both mass limits; the neighbour exclusions of the pixel fit
     (neighbours.csv), including the sources where an earlier survey placed a better-fitting neighbour; the TRICERATOPS means of every case (tri_fpp_runs.csv); the plotted bins and model
     (folded_bins.csv, model_curve.csv) and the out-of-transit level; Rp from (Rp/R*) and R*, a/R* from Kepler's law,
     Teq and insolation; the review's probability table; the independent_review.json blocks against their recorded
     hashes; the credit to the Planet Hunters TESS report in claim, claim_type, credit, the first row and the first
     section; labels, sections and coordinates.
Not re-derived here (they need archives or long runs): the transit MCMC, the null ephemerides and blind searches, the
pixel fits, TRICERATOPS itself, the stellar relations and the Gaia astrometry fits; their outputs are the values in
summary.json.
Options (for the factory's own run): --summary FILE, --root DIR (where the text paths in the summary start),
--sources DIR (re-read every input value from the original result files, rebuild every frozen file from its original
and compare the review summary with the review's verdict).
Exit code 0 if every check passes.
"""
import argparse, csv, hashlib, json, math, re, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--summary", default=str(HERE / "summary.json")); ap.add_argument("--root", default=None); ap.add_argument("--sources", default=None)
args = ap.parse_args()
S = json.load(open(args.summary, encoding="utf-8")); V = S["values"]
ROOT = Path(args.root) if args.root else HERE.parents[2]
fails = []; nchk = [0]


def ok(label, cond, detail=""):
    nchk[0] += 1
    if not cond: fails.append(label); print(f"  [FAIL] {label} {detail}")


def val(k): return V[k]["value"]


def getp(o, path):
    for kk in path.split("/"): o = o[kk]
    return o


def rows(name):
    return list(csv.DictReader(l for l in open(HERE / name, encoding="utf-8") if not l.startswith("#")))


# ------------------------------------------------------------------ 1. derived values
def flat(xs):
    out = []
    for x in xs: out += list(x) if isinstance(x, list) else [x]
    return out

def op(name, xs, pattern=None):
    if name == "halfwidth": return (xs[0][2] - xs[0][0]) / 2
    if name == "plus": return xs[0][2] - xs[0][1]
    if name == "minus": return xs[0][1] - xs[0][0]
    if name in ("idx0", "idx1", "idx2"): return xs[0][int(name[-1])]
    if name == "mul": return xs[0] * xs[1]
    if name == "div": return xs[0] / xs[1]
    if name == "sub": return xs[0] - xs[1]
    if name == "add": return sum(flat(xs))
    if name == "abs": return abs(xs[0])
    if name == "pct": return 100.0 * xs[0]
    if name == "min": return min(flat(xs))
    if name == "max": return max(flat(xs))
    if name == "count": return len(flat(xs))
    if name == "mjd_of_year": return 51544.5 + (xs[0] - 2000.0) * 365.25
    if name == "chi2sf2": return math.exp(-xs[0] / 2.0)                 # chi2 survival function, 2 degrees of freedom
    if name == "hypot": return math.hypot(xs[0], xs[1])
    if name == "regex":
        s = xs[0] if isinstance(xs[0], str) else json.dumps(xs[0], ensure_ascii=False)
        return float(re.search(pattern, s).group(1))
    raise ValueError(name)

print("1. derived values")
nd = 0
for k, v in V.items():
    if "derive" not in v: continue
    d = v["derive"]; name = d[0]; pattern = None; argv = d[1:]
    if name == "regex": pattern = argv[-1]; argv = argv[:-1]
    xs = [a[1] if isinstance(a, list) and a and a[0] == "lit" else val(a) for a in argv]
    got = op(name, xs, pattern); want = v["value"]
    ok(f"derived {k}", math.isclose(got, want, rel_tol=1e-9, abs_tol=1e-12), f"{got} vs {want}"); nd += 1
print(f"   {nd} derived values recomputed")


# ------------------------------------------------------------------ 2. every number in each text
def fmtv(x, f):
    if f == "int": s = f"{int(round(x))}"
    elif f == "comma": s = f"{x:,.0f}"
    elif f == "r10": s = f"{int(round(x / 10.0)) * 10}"
    else: s = f.format(x)
    return s.lstrip("-+")

NUM = re.compile(r"\d+(?:[.,:]\d+)*")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?Z?)?\b|\b\d{2}:\d{2}\b")

def audit(name, text, tokens):
    expl = set()
    for tok, key, f in tokens:
        got = fmtv(val(key), f)
        ok(f"{name}: token {tok} ({key})", got == tok, f"-> {got}")
        expl |= set(NUM.findall(tok)); expl.add(tok)
    t = re.sub(r"https?://\S+", " ", text)
    for ident in sorted(S["identifiers"], key=len, reverse=True): t = re.sub(re.escape(ident) + r"(?![\d.]\d)(?!\d)", " ", t)
    for u in S.get("uat", []): t = t.replace(u, " ")
    t = DATE.sub(" ", t)
    bad = []; nn = 0
    for m in NUM.finditer(t):
        s = m.group(0); a, b = m.start(), m.end(); nn += 1
        pre, pre2, post = t[a - 1:a], t[max(0, a - 2):a], t[b:b + 1]
        if re.match(r"[A-Za-z_]", pre) or re.match(r"[A-Za-z][-‐]", pre2) or re.match(r"[A-Za-z_]", post): continue   # labels: DR4, S87, 2MASS, T14
        if re.fullmatch(r"(19|20)\d\d", s) and 1940 <= int(s) <= 2030: continue                                          # years
        if s in expl or s.rstrip(".") in expl: continue
        bad.append((s, t[max(0, a - 30):b + 15].replace("\n", " ")))
    for s, ctx in bad: ok(f"{name}: unexplained number {s}", False, f"in '...{ctx}...'")
    print(f"   {name}: {len(tokens)} registered numbers re-formatted, {nn} numeric tokens scanned, {len(bad)} unexplained")

print("2. numbers in the text")
TXT = {}
for name, spec in S["texts"].items():
    p = ROOT / spec["path"]; text = p.read_text(encoding="utf-8"); TXT[name] = text
    if name == "entry":
        fm, body = text.split("\n---\n", 1)
        keep = [l for l in fm.split("\n") if not re.match(r"\s+- \[", l) and not re.match(r"\s*(ra_deg|dec_deg|epoch_mjd|fov_arcsec|x_min|x_max|y_min|y_max|y_ref|highlight_x|color):", l)
                and not re.match(r"\s*- path:", l)]
        text = "\n".join(keep) + "\n" + body
    audit(name, text, spec["tokens"])
for name, text in TXT.items():
    ok(f"{name}: no stale timing value", not re.search(r"2\.2e-8|2\.19e-8|2\.2 ?× ?10", text))


# ------------------------------------------------------------------ 3. data and physics
print("3. data and physics")
entry = TXT.get("entry")
G, MSUN, RSUN, AU = 6.674e-11, 1.989e30, 6.957e8, 1.495978707e11
FROZEN = {}
if entry is not None:
    fm = entry.split("\n---\n", 1)[0]; body = entry.split("\n---\n", 1)[1]
    # 3a. box depth of each clean transit, seven reductions; early (sectors 1-69) and late (87-98) seasons
    pt = rows("pertransit.csv")
    def wmean(sel):
        d = np.array([float(r["depth_ppm"]) for r in sel]); s = np.array([float(r["err_ppm"]) for r in sel]); w = 1 / s ** 2
        return float((w * d).sum() / w.sum()), float(1 / math.sqrt(w.sum())), len(sel)
    for red in S["reductions"]:
        m, e, n = wmean([r for r in pt if r["reduction"] == red and r["clean"] == "1"])
        FROZEN.update({f"pertransit.csv#{red}/depth": m, f"pertransit.csv#{red}/err": e, f"pertransit.csv#{red}/n": n})
        print(f"   {red}: {m:.1f} +- {e:.1f} ppm from {n} clean transits")
    for red in ("own_ffi_3x3", "qlp_sap"):
        a = wmean([r for r in pt if r["reduction"] == red and r["clean"] == "1" and int(r["sector"]) <= 69])
        b = wmean([r for r in pt if r["reduction"] == red and r["clean"] == "1" and int(r["sector"]) >= 87])
        FROZEN.update({f"pertransit.csv#{red}/sectors_1_69": a[0], f"pertransit.csv#{red}/sectors_1_69_err": a[1],
                       f"pertransit.csv#{red}/sectors_87_98": b[0], f"pertransit.csv#{red}/sectors_87_98_err": b[1]})
        sig = (a[0] - b[0]) / math.hypot(a[1], b[1])
        ok(f"late sectors lower in {red}, within the quoted sigma range", val("sd_lo") - 0.05 <= sig <= val("sd_hi") + 0.05, f"{sig:.2f}")
        print(f"   {red}: sectors 1-69 {a[0]:.0f} +- {a[1]:.0f}, 87-98 {b[0]:.0f} +- {b[1]:.0f} ppm ({sig:.2f} sigma)")
    # 3b. Gaia DR4 epoch radial velocities: circular orbit that transits at T0 (v = gamma - K sin(2 pi (t - T0) / P))
    rv = rows("gaia_epoch_rv.csv")
    tt = np.array([float(r["btjd"]) for r in rv]); vv = np.array([float(r["rv_kms"]) for r in rv]); ee = np.array([float(r["rv_err_kms"]) for r in rv])
    wr = 1 / ee ** 2; g0 = float((wr * vv).sum() / wr.sum()); chi0 = float((wr * (vv - g0) ** 2).sum())
    A = np.vstack([np.ones_like(tt), -np.sin(2 * np.pi * (tt - val("rv_T0")) / val("rv_P"))]).T
    cov = np.linalg.inv(A.T @ (A * wr[:, None])); beta = cov @ (A.T @ (wr * vv))
    c2 = float((wr * (vv - A @ beta) ** 2).sum()); K = float(beta[1]); sK = math.sqrt(cov[1, 1]) * max(1.0, math.sqrt(c2 / (len(tt) - 2)))
    def mass_mj(Kk, P_d, ms):                                     # mass function, iterated (edge-on, circular)
        G_, MS_, MJ_ = 6.6743e-11, 1.98841e30, 1.89813e27
        f = (Kk * 1e3) ** 3 * P_d * 86400.0 / (2 * np.pi * G_) / MS_; m = (f * ms ** 2) ** (1 / 3)
        for _ in range(50): m = (f * (ms + m) ** 2) ** (1 / 3)
        return m * MS_ / MJ_
    K95, K3 = max(K, 0.0) + 1.645 * sK, max(K, 0.0) + 3.0 * sK
    FROZEN.update({"gaia_epoch_rv.csv#n": len(tt), "gaia_epoch_rv.csv#chi2_const": chi0, "gaia_epoch_rv.csv#K": K, "gaia_epoch_rv.csv#K_err": sK,
                   "gaia_epoch_rv.csv#K95": K95, "gaia_epoch_rv.csv#K3": K3,
                   "gaia_epoch_rv.csv#M95": mass_mj(K95, val("rv_P"), val("Ms")), "gaia_epoch_rv.csv#M3": mass_mj(K3, val("rv_P"), val("Ms"))})
    print(f"   Gaia RVs: {len(tt)} epochs, chi2 {chi0:.1f} for {len(tt) - 1}; K = {K:+.3f} +- {sK:.3f} km/s; K < {K95:.3f} (95%) -> {FROZEN['gaia_epoch_rv.csv#M95']:.2f} M_Jup, "
          f"{K3:.3f} (3 sigma) -> {FROZEN['gaia_epoch_rv.csv#M3']:.2f} M_Jup")
    # 3c. neighbours tested in the pixel fit
    nb = rows("neighbours.csv")
    cap = [r for r in nb if float(r["eclipse_needed"]) <= 1.0]
    worst = min(cap, key=lambda r: float(r["delta_chi2_vs_target"])); near = min(nb, key=lambda r: float(r["sep_arcsec"]))
    FROZEN.update({"neighbours.csv#n": len(nb), "neighbours.csv#n_capable": len(cap), "neighbours.csv#capable_min_delta_chi2": float(worst["delta_chi2_vs_target"]),
                   "neighbours.csv#capable_min_sep": float(worst["sep_arcsec"]), "neighbours.csv#capable_min_eclipse": float(worst["eclipse_needed"]),
                   "neighbours.csv#nearest_sep": float(near["sep_arcsec"]), "neighbours.csv#nearest_eclipse": float(near["eclipse_needed"]),
                   "neighbours.csv#max_sep": max(float(r["sep_arcsec"]) for r in nb), "neighbours.csv#capable_variable": sum(r["phot_variable_flag"] == "VARIABLE" for r in cap)})
    ok("every capable neighbour lies outside the 99.7% region", all(float(r["sep_arcsec"]) > val("px_997") for r in cap))
    cl = [r for r in nb if val("cl_lo") <= float(r["sep_arcsec"]) <= val("cl_hi")]           # where the Zenodo survey put a better-fitting neighbour
    FROZEN.update({"neighbours.csv#n_in_survey_range": len(cl), "neighbours.csv#min_delta_chi2_in_survey_range": min(float(r["delta_chi2_vs_target"]) for r in cl)})
    print(f"   neighbours: {len(nb)} tested, {len(cap)} could make the dip, the closest call delta chi2 {float(worst['delta_chi2_vs_target']):.1f}")
    # 3d. TRICERATOPS runs
    tr = rows("tri_fpp_runs.csv")
    for case in S["tri_sources"]:
        x = np.array([float(r["fpp"]) for r in tr if r["case"] == case])
        FROZEN.update({f"tri_fpp_runs.csv#{case}/mean": float(x.mean()), f"tri_fpp_runs.csv#{case}/sd": float(x.std(ddof=1)), f"tri_fpp_runs.csv#{case}/sem": float(x.std(ddof=1) / math.sqrt(len(x)))})
        ok(f"TRICERATOPS {case}: {int(val('tri_nrun'))} runs", len(x) == int(val("tri_nrun")))
    ok("FPP without companion limits: range = the two cadence sets", val("fpp_none_lo") == min(val("fpp_none_all"), val("fpp_none_short")) and val("fpp_none_hi") == max(val("fpp_none_all"), val("fpp_none_short")))
    ok("companion limits lower the FPP (none > image > image+astrometry)", val("fpp_none_all") > val("fpp_image_all") > val("fpp_gaia_all_all"))
    ok("no case validates by the usual line except hypothetical speckle (not quoted as one)", min(val("fpp_none_all"), val("fpp_image_all")) > val("fpp_line"))
    ok("FPP without limits is carried by STP; EB scenarios below 5e-4", abs(val("stp_none") - val("fpp_none_all")) < 1e-3 and val("eb_sum") < val("eb_line"))
    # 3e. plotted bins and model
    plotted = re.findall(r"^\s+- \[([-\d.]+), ([-\d.]+), ([-\d.]+)\]$", fm, re.M)
    fb = [(r["hours"], r["flux_ppm"], r["err_ppm"]) for r in rows("folded_bins.csv")]
    ok("plotted bins = folded_bins.csv", [tuple(float(x) for x in p_) for p_ in plotted] == [tuple(float(x) for x in f_) for f_ in fb], f"{len(plotted)} vs {len(fb)}")
    mod = re.findall(r"^\s+- \[([-\d.]+), ([-\d.]+)\]$", fm, re.M)
    mc = [(r["hours"], r["model_ppm"]) for r in rows("model_curve.csv")]
    ok("plotted model = model_curve.csv", [tuple(float(x) for x in p_) for p_ in mod] == [tuple(float(x) for x in f_) for f_ in mc], f"{len(mod)} vs {len(mc)}")
    FROZEN["model_curve.csv#min"] = min(float(r[1]) for r in mc)
    ok("model depth within 2 sigma of the fitted mid-transit depth", abs(-FROZEN["model_curve.csv#min"] - val("dep")) < 2 * val("dep_e"), f"{FROZEN['model_curve.csv#min']}")
    h = np.array([float(r[0]) for r in fb]); f_ = np.array([float(r[1]) for r in fb]); e_ = np.array([float(r[2]) for r in fb])
    oot = np.abs(h) > val("T14"); wo = 1 / e_[oot] ** 2; lev = float((wo * f_[oot]).sum() / wo.sum()); elev = float(1 / math.sqrt(wo.sum()))
    ok("out-of-transit level of the fold is zero (3 sigma)", abs(lev) < 3 * elev, f"{lev:.1f} +- {elev:.1f}")
    ins = np.abs(h) < 0.3 * val("T14"); wi = 1 / e_[ins] ** 2
    print(f"   fold: {len(fb)} bins; out-of-transit level {lev:.1f} +- {elev:.1f} ppm; central {float((wi * f_[ins]).sum() / wi.sum()):.0f} +- {float(1 / math.sqrt(wi.sum())):.0f} ppm")
    hl = re.search(r"highlight_x: \[([-\d.]+), ([-\d.]+)\]", fm)
    ok("highlight = T14/2", abs(float(hl.group(2)) - val("T14") / 2) < 6e-4 and abs(float(hl.group(1)) + val("T14") / 2) < 6e-4)
    # 3f. planet and orbit with the review's star
    rp = val("k")
    Rp = rp * val("Rs") * RSUN / 6.3781e6
    ok("Rp = (Rp/R*) x R* within 2%", abs(Rp / val("Rp") - 1) < 0.02, f"{Rp:.3f} vs {val('Rp'):.3f}")
    a = (G * val("Ms") * MSUN * (val("P") * 86400) ** 2 / (4 * math.pi ** 2)) ** (1 / 3); aR = a / (val("Rs") * RSUN)
    ok("a (AU) from Kepler's law within 1%", abs(a / AU / val("a_au") - 1) < 0.01, f"{a / AU:.4f}")
    ok("a/R* from Kepler's law within 1%", abs(aR / val("aR_star") - 1) < 0.01, f"{aR:.2f} vs {val('aR_star'):.2f}")
    teq = val("Teff") * math.sqrt(1 / (2 * aR))
    ok("Teq (zero albedo, full redistribution) within 5 K", abs(teq - val("teq")) < 5, f"{teq:.1f}")
    ok("insolation L / a^2 within 2%", abs(val("Ls") / (a / AU) ** 2 / val("S_earth") - 1) < 0.02, f"{val('Ls') / (a / AU) ** 2:.2f}")
    ok("light-curve density (fit) within 2 sigma of the star's", abs(10 ** val("best")[4] - val("rho_s")) < 2 * val("rho_s_e") + 0.3)
    ok("pixel-fit p = exp(-delta chi2 / 2), 2 dof", abs(math.exp(-val("px_dchi") / 2) - val("px_p")) < 1e-12)
    print(f"   planet: Rp {Rp:.3f} Re; a {a / AU:.4f} AU, a/R* {aR:.2f}, Teq {teq:.0f} K, S {val('Ls') / (a / AU) ** 2:.1f}")
    # 3g. the review's probability table
    ok("p(planet) = 1 - p(false alarm) - p(astrophysical false positive)", abs(1 - val("pr_fa") - val("pr_fp") - val("pr_pl")) < 1e-3)
    split = sum(val(x[0]) for x in S["p_split_keys"].values())
    ok("false-positive rows sum to the total (review rounding, 0.001)", abs(split - val("pr_fp")) < 1e-3, f"{split:.4f} vs {val('pr_fp')}")
    # 3h. independent_review.json: copied blocks against their recorded hashes; counts
    IR = json.load(open(HERE / "independent_review.json", encoding="utf-8"))
    def hsh(o): return hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    for k, hv in S["review_hashes"].items(): ok(f"independent_review.json: {k} unchanged copy of the review", hsh(getp(IR, k)) == hv)
    kinds = {}
    for c in IR["corrections"]["list"]: kinds[c["kind"]] = kinds.get(c["kind"], 0) + 1
    ok("independent_review.json: corrections tally", IR["corrections"]["n"] == len(IR["corrections"]["list"]) == int(val("n_corr")) and kinds == IR["corrections"]["by_kind"], str(kinds))
    for k, row in IR["p_astro_fp_split"].items(): ok(f"independent_review.json: p split {k}", row == [val(x) for x in S["p_split_keys"][k]])
    ok("independent_review.json: p without the Gaia limits", IR["p_planet_without_the_reviews_gaia_limits"] == val("pr_nogaia"))
    ok("independent_review.json: planet probabilities = the quoted ones", IR["p_planet"] == [val("pr_pl"), val("pr_pl_lo"), val("pr_pl_hi")])
    # 3i. frozen values
    for k, v in V.items():
        if "frozen" in v:
            got = FROZEN[v["frozen"]]
            ok(f"frozen {k} ({v['frozen']})", math.isclose(got, v["value"], rel_tol=1e-6, abs_tol=1e-9), f"{got} vs {v['value']}")
    # 3j. coordinates, labels, credit, sections
    gf = lambda k: float(re.search(rf"^\s*{k}:\s*([-\d.]+)", fm, re.M).group(1))
    ok("coords = Gaia DR4", abs(gf("ra_deg") - val("ra")) < 1e-7 and abs(gf("dec_deg") - val("dec")) < 1e-7)
    ok("epoch_mjd = Gaia DR4 reference epoch (J2017.5)", abs(gf("epoch_mjd") - val("epoch_mjd")) < 1e-3 and abs(val("epoch_mjd") - 57936.375) < 1e-9)
    ok("label 'Planet candidate, not validated'", re.search(r'^claim: "Planet candidate, not validated: independent vetting of the Planet Hunters TESS candidate reported by Alaa_Sr', fm, re.M) is not None)
    ok("claim_type is a recovery crediting Alaa_Sr", re.search(r'^claim_type: "recovery \(independent vetting of the Planet Hunters TESS candidate reported by Alaa_Sr on 2026-10-28', fm, re.M) is not None)
    ok("discoverer and discovered_date", re.search(r"^discoverer: '@dazca'$", fm, re.M) is not None and re.search(r"^discovered_date: '2026-12-21'$", fm, re.M) is not None)
    ok("first summary row is the prior reports, naming Alaa_Sr", re.search(r"^summary_rows:\n- label: prior reports\n  value: \"Planet Hunters TESS, Alaa_Sr, 2026-10-28\"", fm, re.M) is not None)
    ok("found_by starts with Alaa_Sr and credits moosehunter21, the SPOC TCE and ExoMiner++",
       re.search(r'^  found_by: "Alaa_Sr \(Planet Hunters TESS, 2026-10-28\)', fm, re.M) is not None
       and all(s in re.search(r"^  found_by: (.*)$", fm, re.M).group(1) for s in ("moosehunter21", "2026-10-30", "SPOC TCE", "ExoMiner++", "orionlee")))
    first = body.split("## Evidence")[0]
    ok("first section credits Alaa_Sr, moosehunter21, the TCE and ExoMiner++", all(s in first for s in ("Alaa_Sr", "2026-10-28", "moosehunter21", "2026-10-30", "SPOC TCE", "ExoMiner++", "4165512")))
    ok("not called a discovery", re.search(r"(?i)not a discovery", fm + body) is not None and not re.search(r"(?i)\bnew planet\b|\bwe discover|\bour discovery", fm + body))
    ok("not called validated", not re.search(r"(?i)(?<!not )\bvalidated planet|\bis validated|statistically validated", fm + body))
    src = re.search(r"^  sources:\n((?:  - .*\n)+)", fm + "\n", re.M).group(1)
    ok("known_check sources: only sources that answered", not re.search(r"SIMBAD|ADS\b|literature|simbad", src), src[:200])
    ok("known_check result names what was not checked", re.search(r"Not checked: ADS", re.search(r"^  result: (.*)$", fm, re.M).group(1)) is not None)
    ok("the Zenodo survey is credited in found_by, the first row, the first section and known_check",
       all("Claybrook 2026" in x for x in (re.search(r"^  found_by: (.*)$", fm, re.M).group(1), fm.split("- label: period")[0], first, src)))
    ok("no template leftovers", "masked: []" not in entry and "[]" not in body)
    ok("standard Skydex sections, in order", re.findall(r"^## (.+)$", body, re.M) == S["sections"])
    sd_ = re.search(r'^short_description: "(.*)"$', fm, re.M).group(1); ok("short_description at most 120 characters", len(sd_) <= 120, str(len(sd_)))
    nw = len(body.split()); ok("body near 250-500 words (at most 600)", 250 <= nw <= 600, f"{nw}"); print(f"   body: {nw} words")
# 3k. (factory) the Talk reply and the PR body
if "pht" in TXT:
    t = TXT["pht"]; nw = len(t.split())
    ok("Talk reply under 350 words", nw < 350, str(nw)); ok("Talk reply has no tables", not re.search(r"^\s*\|", t, re.M))
    ok("Talk reply addresses Alaa_Sr, moosehunter21 and orionlee", all(s in t for s in ("Alaa_Sr", "moosehunter21", "orionlee")))
    ok("Talk reply leaves the CTOI to Alaa_Sr and has the link placeholder", "yours to file" in t and "[Skydex link]" in t)
    print(f"   Talk reply: {nw} words")
if "pr" in TXT:
    ok("PR body ends with the Claude Code line", TXT["pr"].rstrip().endswith("🤖 Generated with [Claude Code](https://claude.com/claude-code)"))
    ok("PR body names no GitHub handle with @", not re.search(r"(?<![\w`'])@\w", TXT["pr"]))


# ------------------------------------------------------------------ 4. (factory only) inputs against the original files
def src_get(src, spec):
    root, rest = spec.split(":", 1); fn, _, path = rest.partition("#")
    f = {"ours": src, "review": src / "s4"}[root] / fn
    if fn.endswith(".md"):                                     # a number read out of the review's text
        return float(re.search(path, f.read_text(encoding="utf-8")).group(1))
    if f not in cache: cache[f] = json.loads(f.read_text(encoding="utf-8"))
    o = cache[f]; parts = [kk for kk in path.split("/") if kk]; i = 0
    while i < len(parts):                                       # keys may contain '/': join greedily
        if isinstance(o, list): o = o[int(parts[i])]; i += 1; continue
        j = i + 1
        while "/".join(parts[i:j]) not in o:
            j += 1
            if j > len(parts): raise KeyError(path)
        o = o["/".join(parts[i:j])]; i = j
    if isinstance(o, str):
        try: o = float(o)
        except ValueError: pass
    return o

if args.sources:
    print("4. inputs re-read from the original result files")
    src = Path(args.sources); cache = {}; nsrc = 0
    for k, v in V.items():
        if "source" not in v: continue
        o = src_get(src, v["source"])
        same = (o == v["value"]) or (isinstance(o, float) and isinstance(v["value"], float) and math.isclose(o, v["value"], rel_tol=1e-12))
        ok(f"source {k}", same, v["source"]); nsrc += 1
    print(f"   {nsrc} inputs match their files")
    # pertransit.csv from the review's per-reduction files
    want = []
    for red in S["reductions"]:
        for r in csv.DictReader(open(src / "s4" / "data" / f"pertransit_{red}.csv", encoding="utf-8")):
            if r["depth"] in ("", "nan") or not math.isfinite(float(r["depth"])): continue
            want.append((red, int(r["n"]), int(r["sector"]), f"{float(r['tc']):.5f}", str(int(r["clean"] == "True")), f"{float(r['depth']) * 1e6:.2f}", f"{float(r['err']) * 1e6:.2f}"))
    ok("pertransit.csv = the review's per-transit files", want == [(r["reduction"], int(r["epoch"]), int(r["sector"]), r["tc_btjd"], r["clean"], r["depth_ppm"], r["err_ppm"]) for r in rows("pertransit.csv")], f"{len(want)} rows")
    ep = json.loads((src / "s4" / "10_gaia_rv.json").read_text(encoding="utf-8"))["epochs"]
    ok("gaia_epoch_rv.csv = the review's valid Gaia DR4 epochs", [(e["btjd"], e["rv"], e["err"]) for e in ep] == [(float(r["btjd"]), float(r["rv_kms"]), float(r["rv_err_kms"])) for r in rows("gaia_epoch_rv.csv")])
    nbs = json.loads((src / "s4" / "08_pixel_fit.json").read_text(encoding="utf-8"))["all"]["neighbours"]
    ok("neighbours.csv = the review's pixel-fit neighbours", [(str(x["source_id"]), f"{x['sep_arcsec']:.3f}", f"{x['delta_chi2_vs_target']:.3f}") for x in nbs]
       == [(r["gaia_dr4_source_id"], r["sep_arcsec"], r["delta_chi2_vs_target"]) for r in rows("neighbours.csv")])
    tr = rows("tri_fpp_runs.csv")
    for case, spec in S["tri_sources"].items():
        o = src_get(src, spec); runs = o.get("FPP") or o.get("runs") or o.get("FPP_runs")
        if runs and isinstance(runs[0], dict): runs = [x["FPP"] for x in runs]
        ok(f"tri_fpp_runs.csv {case} = the review's runs", [float(x) for x in runs] == [float(r["fpp"]) for r in tr if r["case"] == case])
    # the plotted bins, rebuilt from the pipeline's transit windows at the review's ephemeris
    P, T0, half_h, bin_min = val("P"), val("T0"), val("fold_half_h"), val("fold_bin_min")
    t, y, e = [], [], []
    for r in csv.DictReader(l for l in open(src / "windows.csv") if not l.startswith("#")):
        hh = ((float(r["btjd"]) - T0 + 0.5 * P) % P - 0.5 * P) * 24
        if abs(hh) < half_h: t.append(hh); y.append(float(r["rel_flux_ppm"])); e.append(float(r["err_ppm"]))
    t, y, e = map(np.array, (t, y, e)); w = 1 / e ** 2; edges = np.arange(-half_h, half_h + 1e-9, bin_min / 60); rb = []
    for a, b in zip(edges[:-1], edges[1:]):
        m = (t >= a) & (t < b)
        if m.sum() >= 5: rb.append((round(float(a + b) / 2, 3), round(float((w[m] * y[m]).sum() / w[m].sum()), 1), round(float(1 / math.sqrt(w[m].sum())), 1)))
    ok("folded_bins.csv rebuilt from windows.csv", rb == [(float(r["hours"]), float(r["flux_ppm"]), float(r["err_ppm"])) for r in rows("folded_bins.csv")], f"{len(rb)} bins")
    VJ = json.loads((src / "s4" / "verdict.json").read_text(encoding="utf-8")); IR = json.load(open(HERE / "independent_review.json", encoding="utf-8"))
    for k, path in S["review_copies"].items():
        ok(f"independent_review.json: {k} = verdict.json {path}", getp(IR, k) == getp(VJ, path))

print(f"\n{nchk[0]} checks, {len(fails)} failed")
sys.exit(1 if fails else 0)
