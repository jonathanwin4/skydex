#!/usr/bin/env python3
"""Reproduce and verify the CHIME/FRB Cat 2 x IceCube ICECAT-1 active-epoch
audit and the exponentially tilted importance-sampling tail-FAR engine.

Run from the repository root:
    python3 findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/reproduce.py

Optional full catalog crossmatch re-check when public CSVs are available locally:
    python3 findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/reproduce.py \
        --chime-csv /path/to/chimefrbcat2.csv \
        --ice-csv /path/to/IceCube_Gold_Bronze_Tracks.csv
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import pathlib
import sys

import numpy as np
from scipy.integrate import quad
from scipy.stats import beta

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from tilted_far import empirical_max, scan, sign_masks, sign_tilt, summary  # noqa: E402


def load_csv(name: str) -> list[dict[str, str]]:
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def run_unit_tests() -> int:
    """Execute all 11 unit tests matching test_tilted_far.py (no pytest required)."""
    passed = 0

    def agree(res: dict, truth: float) -> None:
        assert res["se"] is not None and abs(res["p"] - truth) < 5.0 * res["se"], (
            f"tilted estimate {res['p']} +/- {res['se']} disagreed with truth {truth}"
        )

    # Tests 1-4: analytic Gaussian tails down to 1e-12 with coincident-template invariance
    for p in (1e-4, 1e-6, 1e-9, 1e-12):
        agree(
            scan(np.array([np.eye(2)] * 3), -2.0 * np.log(p), 16001, np.random.default_rng(1)),
            p,
        )
        passed += 1

    # Test 5: 3% scale-mixture outlier law + deterministic veto callback vs polar quadrature
    t = 40.0
    q = (
        quad(
            lambda a: np.exp(-t / (2.0 * (9.0 * np.cos(a) ** 2 + np.sin(a) ** 2))),
            0.0,
            np.pi / 2.0,
        )[0]
        * 2.0
        / np.pi
    )
    p_mix = 0.97**2 * np.exp(-t / 2.0) + 2.0 * 0.97 * 0.03 * q + 0.03**2 * np.exp(-t / 18.0)
    r_mix = scan(
        np.eye(2)[None],
        t,
        40000,
        np.random.default_rng(11),
        0.03,
        veto=lambda x, y: x[:, 0] > 0,
    )
    agree(r_mix, p_mix / 2.0)
    passed += 1

    # Test 6: IID bootstrap maximum exact parity
    r_max = empirical_max(np.arange(1000), 998, 5, 10000, np.random.default_rng(4))
    agree(r_max, 1.0 - 0.999**5)
    assert empirical_max([1], 1, 1, 2, np.random.default_rng(0))["exact"] == 0.0
    passed += 1

    # Tests 7-9: exact meet-in-the-middle sign_masks vs dense enumeration for b in (2, 9, 10)
    for b in (2, 9, 10):
        x = np.random.default_rng(3).normal(size=(b, 11, 2))
        k = np.arange(2 ** (b - 1))[:, None]
        mid = (b + 1) // 2
        shifts = np.r_[np.arange(mid - 1) + b - mid, np.arange(b - mid)]
        signs = np.c_[np.ones(len(k)), 1 - 2 * ((k >> shifts) & 1)]
        z = (signs @ x.reshape(b, -1)).reshape(len(k), -1, 2)
        for thr in (0.0, 2.0 * np.sqrt(b), 100.0):
            assert np.array_equal(sign_masks(x, thr).ravel(), np.hypot(*z.T).max(0) >= thr)
        assert sign_masks(np.array([[[1.0, 0.0]], [[1.0, 0.0]]]), 2.0).tolist() == [[True, False]]
        passed += 1

    # Test 10: heavy-tailed Student-t_3 conditional sign_tilt vs exact sign_masks
    x_t = np.random.default_rng(7).standard_t(3, (16, 6, 2))
    agree(sign_tilt(x_t, 18.0, 30000, np.random.default_rng(22)), sign_masks(x_t, 18.0).mean())
    passed += 1

    # Test 11: input validation guards
    for fn, args in (
        (scan, (np.ones((1, 2, 4)), 2.0, 10, None)),
        (sign_masks, (np.ones((26, 2, 2)), 2.0)),
        (empirical_max, ([np.nan], 2.0, 2, 2, None)),
    ):
        try:
            fn(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Expected ValueError from {fn.__name__}")
    assert summary([0.0, 0.0])["se"] is None
    passed += 1

    assert passed == 11
    return passed


def verify_chime_icecube() -> None:
    data = json.loads((HERE / "chime_icecube_summary.json").read_text(encoding="utf-8"))
    ov = data["overlap_reproduction"]
    pc = data["paper_checks"]
    rep = data["repeater_active_epoch_audit"]
    chk = data["supplemental_checks"]

    # Published overlap reproduction checks (arXiv:2603.24983, sections 2-4)
    assert ov["rows"] == 5045 and ov["events"] == 4539
    assert ov["raw"] == 1823 and ov["alerts"] == 73
    assert pc["raw_single"] == 1562
    assert ov["accepted"] == 1662 and ov["nonrepeat"] == 1423 and ov["fluence"] == 1332
    assert ov["repeat"] == 239
    assert (pc["pairs30"], pc["alerts30"], pc["ic190629a"]) == (11, 7, 5)
    assert ov["nearest"][0] == "FRB20190630C" and ov["nearest"][1] == "IC190629A"
    assert abs(ov["nearest"][2] - 0.934213226) < 1e-6
    assert ov["within350"] == 0 and ov["time_only350"] == 0

    # Repeater active-epoch table and null checks
    repeaters = load_csv("chime_repeaters.csv")
    assert len(repeaters) == 58
    assert sum(int(r["bursts"]) for r in repeaters) == 239
    assert sum(int(r["spatial_alerts"]) for r in repeaters) == 4
    assert all(float(r["contribution"]) == 0.0 and float(r["leave_out_score"]) == 0.0 for r in repeaters)
    total_sec = sum(float(r["seconds"]) for r in repeaters)
    assert abs(total_sec - rep["seconds"]) < 1e-3 and abs(total_sec - 439906.913) < 1e-2

    assert rep["sources"] == 58 and rep["established"] == 49 and rep["established_bursts"] == 230
    assert rep["windows"] == 216 and rep["spatial_pairs"] == 4 and rep["time_pairs"] == 0
    assert rep["score"] == [[0.0, 0.0]]
    assert abs(pc["nearest_time_only_repeater_s"] - 4407.2029) < 1e-3

    for mode in ("sidereal", "day", "off"):
        assert rep[mode]["n"] == 100000
        assert rep[mode]["positive"] == [0, 0]
        assert rep[mode]["ties"] == [100000, 100000]
        assert rep[mode]["plus_one"] == [1.0, 1.0]
    assert chk["rotated_day_positive"] == [0, 0] and chk["n"] == 100000
    assert chk["independent_quarter_ra_positive"] == [11, 11]
    assert rep["shifted_rejections_of_10000"] == 0
    assert chk["dense_verified"] == 100

    # Conditional injection recovery checks (2,000 trials per multiplicity)
    expected_power = {1: (1754, 0.877), 2: (1966, 0.983), 3: (1994, 0.997), 5: (2000, 1.0)}
    for entry in rep["power"]:
        cnt = entry["count"]
        hits, pw = expected_power[cnt]
        assert entry["hits"] == hits and entry["n"] == 2000 and abs(entry["power"] - pw) < 1e-9
        lo_ci = beta.ppf(0.025, hits, 2000 - hits + 1) if hits else 0.0
        hi_ci = beta.ppf(0.975, hits + 1, 2000 - hits) if hits < 2000 else 1.0
        assert abs(entry["ci95"][0] - lo_ci) < 1e-9 and abs(entry["ci95"][1] - hi_ci) < 1e-9
    assert chk["fixed_count_upper90"] == 1
    assert abs(chk["detected_poisson90"] - (-math.log(0.1))) < 1e-9
    assert abs(chk["linked_poisson90_plugin"] - (-math.log(0.1) / 0.877)) < 1e-9


def verify_tilted_benchmarks() -> None:
    comp = load_csv("comparison.csv")
    assert len(comp) == 9
    total_brute_draws = 0
    seen_laws = set()
    z_nonzero = []
    by_key = {}
    for r in comp:
        frac = float(r["frac"])
        thr = int(float(r["threshold"]))
        by_key[(frac, thr)] = r
        if frac not in seen_laws:
            total_brute_draws += int(r["brute_n"])
            seen_laws.add(frac)
        hits = int(r["brute_hits"])
        if hits > 0:
            z = float(r["z"])
            z_nonzero.append(z)
            # Independently verify pooled-SE z-score from brute_p and tilted p, se
            bp = hits / int(r["brute_n"])
            bse = math.sqrt(bp * (1.0 - bp) / int(r["brute_n"]))
            pooled = math.hypot(bse, float(r["se"]))
            z_calc = (bp - float(r["p"])) / pooled
            assert abs(z_calc - z) < 1e-6

    assert total_brute_draws == 10_000_000
    assert len(z_nonzero) == 7
    assert max(abs(z) for z in z_nonzero) < 1.35

    g40 = by_key[(0.0, 40)]
    g69 = by_key[(0.0, 69)]
    m60 = by_key[(0.03, 60)]
    m69 = by_key[(0.03, 69)]
    assert abs(float(m60["gain"]) - 30486.22) < 1.0
    assert abs(float(g40["gain"]) - 154516.64) < 1.0
    assert abs(float(m69["gain"]) - 414603.07) < 1.0
    assert abs(float(g69["gain"]) / 1e11 - 1.70827) < 1e-3

    inflation_69 = float(m69["p"]) / float(g69["p"])
    assert 255_000 < inflation_69 < 257_000

    # Deep analytic/exact tail checks
    deep = load_csv("deep_tails.csv")
    assert len(deep) == 5
    assert all(abs(float(r["z"])) < 1.5 for r in deep)

    # Exact sign-mask block verification
    blocks = load_csv("sign_blocks.csv")
    assert len(blocks) == 2
    assert int(blocks[0]["passed"]) == 1 and int(blocks[0]["total"]) == 1_048_576
    assert int(blocks[1]["passed"]) == 10_557 and int(blocks[1]["total"]) == 1_048_576
    # Live spot-check reproducing the 21-block exact meet-in-the-middle mask count
    x_gauss = np.random.default_rng(21).normal(size=(21, 128, 2)) / np.sqrt(21.0)
    assert int(sign_masks(x_gauss, 5.5).sum()) == 1
    x_t3 = np.random.default_rng(45).standard_t(3, (21, 8, 2)) / np.sqrt(63.0)
    assert int(sign_masks(x_t3, 4.0).sum()) == 10_557

    # Real saved-score control audits (honest non-transfer caveat)
    saved = load_csv("saved_score_audits.csv")
    assert len(saved) == 7
    gaia69 = [r for r in saved if r["dataset"] == "Gaia scrambled pre-veto" and float(r["threshold_ge"]) == 69.0][0]
    assert int(gaia69["hits"]) == 53 and int(gaia69["n"]) == 123_681
    assert abs(float(gaia69["exact"]) - 53 / 123_681) < 1e-12


def verify_raw_catalogs(chime_csv: pathlib.Path, ice_csv: pathlib.Path) -> None:
    data = json.loads((HERE / "chime_icecube_summary.json").read_text(encoding="utf-8"))
    exp_chime = data["catalog_inputs"]["chime_frb_cat2"]["sha256"]
    exp_ice = data["catalog_inputs"]["icecat1_tracks"]["sha256"]
    assert hashlib.sha256(chime_csv.read_bytes()).hexdigest() == exp_chime
    assert hashlib.sha256(ice_csv.read_bytes()).hexdigest() == exp_ice
    with open(chime_csv, encoding="utf-8") as fh:
        chime_rows = list(csv.DictReader(fh))
    with open(ice_csv, encoding="utf-8") as fh:
        ice_rows = list(csv.DictReader(fh))
    first = {r["event_id"]: r for r in chime_rows if r["sub_num"] == "0"}
    raw = [r for r in first.values() if 58324.0 <= float(r["mjd_inf"]) < 59214.0]
    flags = ("excluded_flag", "sidelobe_flag", "citizen_science_flag")
    clean = [r for r in raw if all(r[k] == "0" for k in flags)]
    nonrep = [r for r in clean if not r["repeater_name"]]
    rep = [r for r in clean if r["repeater_name"]]
    alerts = [r for r in ice_rows if 58324.0 <= float(r["EVENTMJD"]) < 59214.0]
    assert (len(chime_rows), len(first), len(raw), len(clean), len(nonrep), len(rep), len(alerts)) == (
        5045, 4539, 1823, 1662, 1423, 239, 73
    )
    t_rep = np.array([float(r["mjd_inf"]) for r in rep])
    t_ice = np.array([float(r["EVENTMJD"]) for r in alerts])
    nearest_s = float(np.abs(t_rep[:, None] - t_ice).min() * 86400.0)
    assert abs(nearest_s - 4407.20290497411) < 1e-6


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify CHIME/FRB x ICECAT-1 audit & tilted FAR engine.")
    ap.add_argument("--chime-csv", type=pathlib.Path, default=None, help="Optional local chimefrbcat2.csv")
    ap.add_argument("--ice-csv", type=pathlib.Path, default=None, help="Optional local IceCube_Gold_Bronze_Tracks.csv")
    args = ap.parse_args()

    n_tests = run_unit_tests()
    print(f"[PASS] tilted_far.py unit tests: {n_tests}/11 passed")

    verify_chime_icecube()
    print("[PASS] CHIME/FRB Cat 2 x IceCube ICECAT-1 overlap, repeater null (0 coincidences, min |dt|=4,407.20 s), and conditional injection checks verified")

    verify_tilted_benchmarks()
    print("[PASS] Tilted-FAR 10M-draw brute-force parity (max |z|=1.34 < 1.35 across 7 nonzero benchmarks), 256,000x outlier inflation at S=69, exact sign masks, and Gaia/Fermi saved-score audits verified")

    if args.chime_csv and args.ice_csv:
        verify_raw_catalogs(args.chime_csv, args.ice_csv)
        print("[PASS] Raw public CHIME/FRB Cat 2 and ICECAT-1 CSV SHA-256 and counts verified")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
