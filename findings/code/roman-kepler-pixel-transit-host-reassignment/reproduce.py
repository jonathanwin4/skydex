#!/usr/bin/env python3
"""Pure-stdlib verification script for Roman F146 x Kepler Q1-Q17 pixel-level
transit host reassignment across 108 KOIs, 70 real Kepler controls, and 624
pre-detrend pixel-level injections.

Reads only the committed derived tables in this directory:
  - host_reassignment_108_kois.csv
  - controls_and_injections.json
"""
from __future__ import annotations

import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else float("nan")


def one_sided_zero_ul95(n: int) -> float:
    """Exact Clopper-Pearson 95% upper confidence bound for 0/n successes."""
    return 1.0 - (0.05 ** (1.0 / n))


def main() -> int:
    here = Path(__file__).resolve().parent
    csv_path = here / "host_reassignment_108_kois.csv"
    ctrl_path = here / "controls_and_injections.json"

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    with ctrl_path.open("r", encoding="utf-8") as f:
        ctrl = json.load(f)

    # 1. Science sample summary (108 KOIs across 90 hosts)
    verdicts = Counter(r["verdict"] for r in rows)
    disps = Counter(r["koi_disposition"] for r in rows)
    unique_hosts = {r["kepid"] for r in rows}
    hi_snr = [r for r in rows if float(r["koi_model_snr"]) > 30.0]
    hi_verdicts = Counter(r["verdict"] for r in hi_snr)

    by_host: dict[str, list[dict[str, str]]] = {}
    for r in rows:
        by_host.setdefault(r["kepid"], []).append(r)
    multi_hosts = {k: v for k, v in by_host.items() if len(v) >= 2}
    split_hosts = [
        k for k, v in multi_hosts.items()
        if any(r["verdict"] == "COMPANION_SECURE" for r in v)
        and any(r["verdict"] == "PRIMARY_SECURE" for r in v)
    ]

    assert len(rows) == 108, f"Expected 108 KOIs, got {len(rows)}"
    assert len(unique_hosts) == 90, f"Expected 90 hosts, got {len(unique_hosts)}"
    assert len(hi_snr) == 27, f"Expected 27 high-SNR KOIs, got {len(hi_snr)}"
    assert verdicts["COMPANION_SECURE"] == 5
    assert verdicts["COMPANION_CANDIDATE"] == 2
    assert verdicts["UNMODELED_FIELD_OFFSET"] == 5
    assert verdicts["PRIMARY_SECURE"] == 20
    assert verdicts["PRIMARY_LIKELY"] == 17
    assert verdicts["UNRESOLVED"] == 59
    assert hi_verdicts["PRIMARY_SECURE"] + hi_verdicts["PRIMARY_LIKELY"] == 20
    assert len(multi_hosts) == 13 and sum(len(v) for v in multi_hosts.values()) == 31
    assert len(split_hosts) == 0

    print("=== Science Sample (108 KOIs / 90 Kepler Hosts) ===")
    print(f"Dispositions: CONFIRMED={disps['CONFIRMED']}, CANDIDATE={disps['CANDIDATE']}")
    for k in (
        "COMPANION_SECURE",
        "COMPANION_CANDIDATE",
        "UNMODELED_FIELD_OFFSET",
        "PRIMARY_SECURE",
        "PRIMARY_LIKELY",
        "UNRESOLVED",
    ):
        print(f"  {k:24s}: {verdicts[k]:3d}  (SNR>30: {hi_verdicts[k]:2d}/27)")
    print(f"Multi-KOI hosts: {len(multi_hosts)} hosts ({sum(len(v) for v in multi_hosts.values())} KOIs), secure splits: {len(split_hosts)}")

    # 2. Real Kepler controls
    c_on = ctrl["isolated_ontarget_controls"]
    c_eb = ctrl["certified_offtarget_eb_controls"]
    offs_on = sorted(r["offset_arcsec"] for r in c_on)
    med_on = statistics.median(offs_on)
    on_gt3 = sum(r["offset_sig"] > 3.0 for r in c_on)
    on_gt4 = sum(r["offset_sig"] > 4.0 for r in c_on)
    eb_gt3 = sum(r["offset_sig"] > 3.0 for r in c_eb)

    e_pairs = [(r["dr25_mra"], r["dE_arcsec"]) for r in c_eb if r["dr25_mra"] is not None]
    n_pairs = [(r["dr25_mdec"], r["dN_arcsec"]) for r in c_eb if r["dr25_mdec"] is not None]
    r_e_all = pearson_r([a for a, _ in e_pairs], [b for _, b in e_pairs])
    r_n_all = pearson_r([a for a, _ in n_pairs], [b for _, b in n_pairs])
    e_cl = [(a, b) for a, b in e_pairs if abs(a - b) < 1.5]
    n_cl = [(a, b) for a, b in n_pairs if abs(a - b) < 1.5]
    r_e_cl = pearson_r([a for a, _ in e_cl], [b for _, b in e_cl])
    r_n_cl = pearson_r([a for a, _ in n_cl], [b for _, b in n_cl])

    assert len(c_on) == 35 and len(c_eb) == 35
    assert eb_gt3 == 34

    print("\n=== Real Kepler Controls (n=70) ===")
    print(f"Isolated On-Target (n={len(c_on)}): median={med_on:.3f}\", >3sig={on_gt3}/{len(c_on)}, >4sig={on_gt4}/{len(c_on)}")
    print(
        f"Certified Off-Target EBs (n={len(c_eb)}): detected >3sig = {eb_gt3}/{len(c_eb)} ({100.0*eb_gt3/len(c_eb):.1f}%)"
    )
    print(
        f"DR25 WCS Parity: r_E={r_e_all:.3f} (clean {len(e_cl)}/{len(e_pairs)}: {r_e_cl:.3f}), "
        f"r_N={r_n_all:.3f} (clean {len(n_cl)}/{len(n_pairs)}: {r_n_cl:.3f})"
    )

    # 3. Pre-detrend pixel-level injection grid (n=624)
    cells = ctrl["pre_detrend_injection_grid"]["cells"]
    tot_c = sum(c["n_comp"] for c in cells)
    rec_c = sum(c["n_comp_recovered"] for c in cells)
    tot_p = sum(c["n_prim"] for c in cells)
    fp_p = sum(c["n_prim_false_assign"] for c in cells)

    val_cells = [c for c in cells if c["snr_inj"] >= 50 and c["sep_arcsec"] >= 0.55]
    vc_tot = sum(c["n_comp"] for c in val_cells)
    vc_rec = sum(c["n_comp_recovered"] for c in val_cells)
    vp_tot = sum(c["n_prim"] for c in val_cells)
    vp_fp = sum(c["n_prim_false_assign"] for c in val_cells)
    ul95_fp = one_sided_zero_ul95(vp_tot)

    assert tot_c + tot_p == 624
    assert rec_c == 288 and fp_p == 6
    assert vc_tot == 156 and vc_rec == 154 and vp_tot == 156 and vp_fp == 0

    print("\n=== Pre-Detrend Pixel-Level Injections (n=624) ===")
    print(
        f"All cells (0.35\"-1.15\", SNR 20-120): recovery={rec_c}/{tot_c} ({100.0*rec_c/tot_c:.1f}%), "
        f"primary FP={fp_p}/{tot_p} ({100.0*fp_p/tot_p:.2f}%)"
    )
    print(
        f"Validated cell (sep>=0.55\", SNR>=50): recovery={vc_rec}/{vc_tot} ({100.0*vc_rec/vc_tot:.1f}%), "
        f"primary FP={vp_fp}/{vp_tot} ({100.0*vp_fp/vp_tot:.2f}%, 95% UL={100.0*ul95_fp:.2f}%)"
    )

    # 4. Highlight table
    print("\n=== Companion Reassignments & Unmodeled Field Offsets ===")
    for r in rows:
        if r["verdict"] in ("COMPANION_SECURE", "COMPANION_CANDIDATE", "UNMODELED_FIELD_OFFSET"):
            label = r["kepler_name"] or r["koi_disposition"]
            print(
                f"  {r['kepoi_name']} ({label:13s}) | {r['verdict']:22s} | "
                f"dE={float(r['dE_arcsec']):+.2f}+/-{float(r['dE_err']):.2f}\", "
                f"dN={float(r['dN_arcsec']):+.2f}+/-{float(r['dN_err']):.2f}\" | "
                f"sep={float(r['best_nb_sep_arcsec']):.2f}\" dF146={float(r['best_nb_dmag_f146']):.2f} "
                f"({r['best_nb_provenance']}) | rolls={r['n_rolls_favor']}/{r['n_rolls_total']} | "
                f"Rp: {r['koi_prad_orig']}->{r['rp_if_companion_kp']} R_earth"
            )

    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
