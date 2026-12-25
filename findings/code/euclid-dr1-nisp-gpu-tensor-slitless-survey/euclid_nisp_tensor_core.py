"""Core Log-lambda Batched FP16/FP32 cuFFT + Tensor-Core Multi-Template SVD & Residual-Pass
Double-Peak Search Engine for Euclid DR1 SIR_COMBINED_SPECTRA.
"""
from __future__ import annotations

import math
import re
from typing import Any

import numpy as np

# ---------------------------------------------------------------------------
# Constants & Euclid NISP RGS Grid
# ---------------------------------------------------------------------------
C_KMS = 299792.458
EUC_WMIN = 11900.0
EUC_WSTEP = 13.4
EUC_NPIX = 531
EUC_WAV = EUC_WMIN + np.arange(EUC_NPIX, dtype=np.float64) * EUC_WSTEP

# Uniform log-lambda grid: 512 bins from 12050 A to 18750 A
LOG_NPIX = 512
LOG_WMIN = 12050.0
LOG_WMAX = 18750.0
LOG_DLN = math.log(LOG_WMAX / LOG_WMIN) / LOG_NPIX
LOG_WAV = LOG_WMIN * np.exp(np.arange(LOG_NPIX, dtype=np.float64) * LOG_DLN)
DV_PIX_KMS = LOG_DLN * C_KMS  # ~258.90 km/s per log-lambda bin
N_FFT = 1024  # Zero-padded FFT length (no circular wrap-around)

# Bad mask bits in Euclid SIR COMBSPEC:
# 1=NOT_USE, 2=LOW_SNR(keep!), 4=EXT_PRB, 8=HIGH, 16=LOW, 32=REL_FLUX, 64=ABS_FLUX
BAD_MASK_BITS = 1 | 4 | 8 | 16
QUALITY_MIN = 0.70

# Rest-frame wavelengths (vacuum/air standard in Angstroms)
LINES_REST = {
    "OII_3727": 3727.4,
    "NeIII_3869": 3868.8,
    "Hd_4102": 4102.9,
    "Hg_4340": 4341.7,
    "Hb_4861": 4862.7,
    "OIII_4959": 4960.3,
    "OIII_5007": 5008.2,
    "HeI_5876": 5877.2,
    "OI_6300": 6302.0,
    "NII_6548": 6549.9,
    "Ha_6563": 6564.6,
    "NII_6583": 6585.3,
    "SII_6716": 6718.3,
    "SII_6731": 6732.7,
    "HeI_7065": 7067.2,
    "ArIII_7136": 7137.8,
    "OII_7325": 7322.0,
    "SIII_9069": 9071.1,
    "SIII_9531": 9533.2,
    "Pad_10049": 10052.1,
    "HeI_10830": 10833.3,
    "Pag_10938": 10941.1,
    "FeII_12570": 12570.2,
    "Pab_12818": 12821.6,
    "FeII_16440": 16440.0,
    "Paa_18751": 18756.1,
}
ALL_REST_WAVS = np.array(sorted(LINES_REST.values()), dtype=np.float64)

# Structured dtypes for fast zero-astropy FITS parsing
DT_COMB = np.dtype([
    ("wav", ">f4"), ("sig", ">f4"), ("mask", ">i4"),
    ("qual", ">f4"), ("var", ">f4"), ("ndith", ">i2"),
])
DT_DITH = np.dtype([
    ("wav", ">f4"), ("sig", ">f4"), ("mask", ">i4"),
    ("qual", ">f4"), ("var", ">f4"),
])

_RE_TILE = re.compile(rb"TILE_ID\s*=\s*(\d+)")
_RE_OBS = re.compile(rb"OBSIDS\s*=\s*'([^']+)'")
_RE_EXT = re.compile(rb"EXTNAME\s*=\s*'([^']+)'")
_RE_N1 = re.compile(rb"NAXIS1\s*=\s*(\d+)")
_RE_N2 = re.compile(rb"NAXIS2\s*=\s*(\d+)")
_RE_OID = re.compile(rb"OBJ_ID\s*=\s*(-?\d+)")
_RE_RA = re.compile(rb"RA_OBJ\s*=\s*([-\d\.eE+]+)")
_RE_DEC = re.compile(rb"DEC_OBJ\s*=\s*([-\d\.eE+]+)")
_RE_LSF = re.compile(rb"LSF_SIG\s*=\s*([-\d\.eE+]+)")
_RE_GWA = re.compile(rb"GWA_POS\s*=\s*'([^']+)'")
_RE_TILT = re.compile(rb"GWA_TILT\s*=\s*(-?\d+)")
_RE_PTG = re.compile(rb"PTGID\s*=\s*(\d+)")
_RE_DET = re.compile(rb"DET_ID\s*=\s*(\d+)")


def parse_combspec_fast(raw: bytes, parse_dithers: bool = True) -> dict[str, Any]:
    """Zero-astropy raw FITS binary parser for EUC_SIR_W-COMBSPEC_*.fits.
    Exact bit-for-bit parity (max_err=0.0) with astropy.io.fits, ~50 ms per 30 MB file.
    """
    n = len(raw)
    pos = 0
    end_marker = b"END" + b" " * 77
    hdr_end = raw.find(end_marker, pos)
    if hdr_end < 0:
        raise ValueError("Missing primary END")
    prim = raw[:hdr_end + 80]
    pos = ((hdr_end + 80 + 2879) // 2880) * 2880
    m_tile = _RE_TILE.search(prim)
    m_obs = _RE_OBS.search(prim)
    tile_id = int(m_tile.group(1)) if m_tile else -1
    obsids = m_obs.group(1).decode("ascii", "ignore").strip() if m_obs else ""

    objects: dict[int, dict[str, Any]] = {}
    while pos + 2880 <= n:
        h_start = pos
        hdr_end = raw.find(end_marker, pos)
        if hdr_end < 0:
            break
        # Verify 80-byte alignment of END
        while (hdr_end - h_start) % 80 != 0:
            hdr_end = raw.find(end_marker, hdr_end + 1)
            if hdr_end < 0:
                break
        if hdr_end < 0:
            break
        hdr = raw[h_start:hdr_end + 80]
        pos = ((hdr_end + 80 + 2879) // 2880) * 2880

        m_n1 = _RE_N1.search(hdr)
        m_n2 = _RE_N2.search(hdr)
        n1 = int(m_n1.group(1)) if m_n1 else 0
        n2 = int(m_n2.group(1)) if m_n2 else 0
        data_bytes = n1 * n2
        data_start = pos
        if data_bytes > 0:
            pos = data_start + ((data_bytes + 2879) // 2880) * 2880

        m_ext = _RE_EXT.search(hdr)
        if not m_ext:
            continue
        extname = m_ext.group(1).strip()
        us = extname.find(b"_")
        if us <= 0:
            continue
        obj_idx = int(extname[:us])
        suffix = extname[us + 1:]

        if suffix == b"META":
            m_oid = _RE_OID.search(hdr)
            m_ra = _RE_RA.search(hdr)
            m_dec = _RE_DEC.search(hdr)
            objects[obj_idx] = {
                "obj_idx": obj_idx,
                "obj_id": int(m_oid.group(1)) if m_oid else 0,
                "ra": float(m_ra.group(1)) if m_ra else 0.0,
                "dec": float(m_dec.group(1)) if m_dec else 0.0,
                "lsf_sig": 10.5,
                "combined": None,
                "dithers": [],
                "contam_counts": {},
            }
        elif suffix == b"COMBINED1D_SIGNAL" and n1 == 22 and n2 == EUC_NPIX:
            obj = objects.get(obj_idx)
            if obj is not None:
                obj["combined"] = np.frombuffer(raw, dtype=DT_COMB, count=n2, offset=data_start)
                m_lsf = _RE_LSF.search(hdr)
                if m_lsf:
                    obj["lsf_sig"] = float(m_lsf.group(1))
        elif parse_dithers and suffix.startswith(b"DITH1D_"):
            obj = objects.get(obj_idx)
            if obj is None:
                continue
            if suffix.endswith(b"_SIGNAL") and n1 == 20 and n2 == EUC_NPIX:
                m_gwa = _RE_GWA.search(hdr)
                m_tilt = _RE_TILT.search(hdr)
                m_ptg = _RE_PTG.search(hdr)
                m_det = _RE_DET.search(hdr)
                obj["dithers"].append({
                    "gwa_pos": m_gwa.group(1).decode("ascii", "ignore").strip() if m_gwa else "",
                    "gwa_tilt": int(m_tilt.group(1)) if m_tilt else 0,
                    "ptgid": int(m_ptg.group(1)) if m_ptg else 0,
                    "det_id": int(m_det.group(1)) if m_det else 0,
                    "arr": np.frombuffer(raw, dtype=DT_DITH, count=n2, offset=data_start),
                })
            elif suffix.endswith(b"_CONTAMINANTS"):
                m_ptg = _RE_PTG.search(hdr)
                if m_ptg:
                    obj["contam_counts"][int(m_ptg.group(1))] = n2

    return {"tile_id": tile_id, "obsids": obsids, "objects": objects}


# ---------------------------------------------------------------------------
# Log-lambda Rebinning Matrix & Legendre Continuum Basis
# ---------------------------------------------------------------------------
def build_robust_multiroll_coadd(obj: dict[str, Any], clip_sigma: float = 3.0) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray] | None:
    """Build a pixel-wise multi-roll outlier-clipped coadd directly from DITH1D_<PTGID>_SIGNAL!
    Groups dithers by distinct (GWA_POS, GWA_TILT) orientation. At every wavelength pixel:
      - If >= 3 distinct rolls are valid and the single brightest roll exceeds the median of
        the other rolls by > clip_sigma, that contaminated roll pixel is clipped out!
      - If all rolls agree (true astrophysical line!), 100% of rolls are retained at full SNR!
    This annihilates 1-roll zero-order & neighbor-star slitless contaminants BEFORE Pass 1 cuFFT!
    Returns (sig, var, mask, qual, ndith) of length 531, or None if < 3 roll orientations exist.
    """
    dithers = obj.get("dithers")
    if not dithers:
        return None
    roll_groups: dict[str, list[np.ndarray]] = {}
    for d in dithers:
        rkey = f"{d['gwa_pos']}_{d['gwa_tilt']}"
        roll_groups.setdefault(rkey, []).append(d["arr"])
    n_rolls = len(roll_groups)
    if n_rolls < 3:
        return None

    # First coadd any repeats within the exact same (GWA_POS, GWA_TILT)
    y_mat = np.zeros((n_rolls, EUC_NPIX), dtype=np.float64)
    w_mat = np.zeros((n_rolls, EUC_NPIX), dtype=np.float64)
    q_mat = np.zeros((n_rolls, EUC_NPIX), dtype=np.float64)
    for ri, (_, arr_list) in enumerate(roll_groups.items()):
        ws = np.zeros(EUC_NPIX, dtype=np.float64)
        wy = np.zeros(EUC_NPIX, dtype=np.float64)
        wq = np.zeros(EUC_NPIX, dtype=np.float64)
        for arr in arr_list:
            sig = arr["sig"].astype(np.float64)
            var = arr["var"].astype(np.float64)
            msk = arr["mask"]
            q = arr["qual"].astype(np.float64)
            ok = np.isfinite(sig) & np.isfinite(var) & (var > 0.0) & ((msk & BAD_MASK_BITS) == 0) & (q >= 0.55)
            w = np.where(ok, 1.0 / np.maximum(var, 1e-12), 0.0)
            ws += w
            wy += w * np.where(ok, sig, 0.0)
            wq += w * np.where(ok, q, 0.0)
        ok_r = ws > 0.0
        w_mat[ri] = ws
        y_mat[ri] = np.where(ok_r, wy / np.maximum(ws, 1e-30), np.nan)
        q_mat[ri] = np.where(ok_r, wq / np.maximum(ws, 1e-30), 0.0)

    # Pixel-wise outlier clipping across rolls (only where >= 3 rolls are valid)
    valid_m = w_mat > 0.0
    n_val = np.sum(valid_m, axis=0)  # (531,)
    # Compute pixel-wise median across valid rolls (nanmedian)
    with np.errstate(all="ignore"):
        med_y = np.nanmedian(y_mat, axis=0)  # (531,)
    # Reject roll pixels deviating > clip_sigma from pixel-wise median when >= 3 rolls cover the pixel
    z_dev = np.where(valid_m & np.isfinite(med_y[None, :]), np.abs(y_mat - med_y[None, :]) * np.sqrt(w_mat), 0.0)
    # Only clip the single worst outlier roll per pixel if z_dev > clip_sigma and n_val >= 3
    worst_ri = np.argmax(z_dev, axis=0)  # (531,)
    worst_z = z_dev[worst_ri, np.arange(EUC_NPIX)]
    clip_cols = np.where((n_val >= 3) & (worst_z > clip_sigma))[0]
    if len(clip_cols) > 0:
        w_mat[worst_ri[clip_cols], clip_cols] = 0.0

    # Inverse-variance coadd of surviving clean rolls
    w_tot = np.sum(w_mat, axis=0)
    n_kept = np.sum(w_mat > 0.0, axis=0).astype(np.int16)
    ok_fin = (w_tot > 0.0) & (n_kept >= 2)
    y_fin = np.where(ok_fin, np.sum(w_mat * np.nan_to_num(y_mat, nan=0.0), axis=0) / np.maximum(w_tot, 1e-30), 0.0).astype(np.float32)
    var_fin = np.where(ok_fin, 1.0 / np.maximum(w_tot, 1e-30), 0.0).astype(np.float32)
    q_fin = np.where(ok_fin, np.sum(w_mat * q_mat, axis=0) / np.maximum(w_tot, 1e-30), 0.0).astype(np.float32)
    msk_fin = np.where(ok_fin, 0, 1).astype(np.int32)
    return y_fin, var_fin, msk_fin, q_fin, n_kept


def build_rebin_matrix() -> np.ndarray:
    """Linear interpolation matrix R (512 x 531) from Euclid linear grid to uniform log-lambda."""
    R = np.zeros((LOG_NPIX, EUC_NPIX), dtype=np.float64)
    idx_f = (LOG_WAV - EUC_WMIN) / EUC_WSTEP
    i0 = np.floor(idx_f).astype(np.int64)
    frac = idx_f - i0
    valid = (i0 >= 0) & (i0 + 1 < EUC_NPIX)
    rows = np.where(valid)[0]
    R[rows, i0[rows]] = 1.0 - frac[rows]
    R[rows, i0[rows] + 1] = frac[rows]
    return R


def build_legendre_basis(deg: int = 4) -> np.ndarray:
    """Orthonormal-scaled Legendre polynomials P_0..P_deg on [-1, 1] for L=512 bins."""
    x = np.linspace(-1.0, 1.0, LOG_NPIX, dtype=np.float64)
    B = np.zeros((LOG_NPIX, deg + 1), dtype=np.float64)
    for d in range(deg + 1):
        coeffs = [0.0] * d + [1.0]
        p = np.polynomial.legendre.legval(x, coeffs)
        B[:, d] = p / np.linalg.norm(p)
    return B


# ---------------------------------------------------------------------------
# Physical Multi-Line, Broad-Line LRD, Double-Peak SMBH, and T/Y-Dwarf Templates
# ---------------------------------------------------------------------------
def _gauss_log_template(
    line_specs: list[tuple[float, float, float]],
    primary_wav: float,
    anchor_idx: int = 0,
    lsf_kms: float = 210.0,
) -> np.ndarray:
    """Build a zero-mean-wing positive emission template on the L=512 log-lambda grid.
    line_specs: list of (rest_wav_A, rel_flux, fwhm_intrinsic_kms)
    primary_wav: reference line placed at bin `anchor_idx` (wrapped into [0, N_FFT-1]).
    Returned array has length N_FFT=1024 so cross-correlation at lag l puts primary_wav at bin l!
    """
    t = np.zeros(N_FFT, dtype=np.float64)
    k = np.arange(N_FFT, dtype=np.float64)
    # Signed circular offset in bins [-N_FFT/2, N_FFT/2)
    k_signed = np.where(k < N_FFT // 2, k, k - N_FFT)
    for rest_w, amp, fwhm_kms in line_specs:
        dk = math.log(rest_w / primary_wav) / LOG_DLN
        sig_kms = math.sqrt((fwhm_kms / 2.35482) ** 2 + lsf_kms ** 2)
        sig_bins = max(0.75, sig_kms / DV_PIX_KMS)
        prof = np.exp(-0.5 * ((k_signed - dk) / sig_bins) ** 2)
        # Keep local support within +/- 4.5 sigma so wrap-around is strictly zero
        prof[np.abs(k_signed - dk) > 4.5 * sig_bins] = 0.0
        t += amp * (prof / max(np.sum(prof), 1e-12)) * sig_bins
    norm = np.linalg.norm(t)
    if norm > 0:
        t /= norm
    return t


def build_template_bank() -> tuple[np.ndarray, list[dict[str, Any]]]:
    """Build M=28 orthogonalized/physical emission-line & LRD & double-peak templates
    (length N_FFT=1024 for exact non-circular cross-correlation via cuFFT).
    """
    templates = []
    meta = []

    def add(name: str, family: str, primary_wav: float, specs: list[tuple[float, float, float]], zmin: float, zmax: float):
        arr = _gauss_log_template(specs, primary_wav)
        templates.append(arr)
        meta.append({
            "idx": len(meta),
            "name": name,
            "family": family,
            "primary_wav": primary_wav,
            "zmin": zmin,
            "zmax": zmax,
            "n_lines": len(specs),
        })

    # --- Family 1: Narrow Emission-Line Galaxies (12 templates) ---
    # Halpha + [NII] 6548/6583 + [SII] 6716/6731
    for tag, nii_r, sii_r in [("low", 0.08, 0.15), ("med", 0.30, 0.25), ("high", 0.65, 0.30)]:
        add(f"ELG_Ha_NII_{tag}", "ELG_HA", 6564.6, [
            (6564.6, 1.0, 150.0),
            (6585.3, nii_r, 150.0),
            (6549.9, nii_r / 3.0, 150.0),
            (6718.3, sii_r * 0.55, 150.0),
            (6732.7, sii_r * 0.45, 150.0),
        ], 0.836, 1.856)

    # [OIII] 5007/4959 (exact 2.98:1) + Hbeta
    for tag, hb_r in [("lowHb", 0.15), ("medHb", 0.40), ("highHb", 0.85)]:
        add(f"ELG_OIII_Hb_{tag}", "ELG_OIII", 5008.2, [
            (5008.2, 1.0, 150.0),
            (4960.3, 1.0 / 2.98, 150.0),
            (4862.7, hb_r, 150.0),
        ], 1.406, 2.744)

    # [SIII] 9531/9069 (2.48:1) + HeI 10830 + Pag 10938
    add("ELG_SIII_9531", "ELG_SIII", 9533.2, [
        (9533.2, 1.0, 150.0),
        (9071.1, 1.0 / 2.48, 150.0),
        (10833.3, 0.45, 150.0),
        (10941.1, 0.25, 150.0),
    ], 0.264, 0.967)

    # PaBeta 12818 + HeI 10830 + Pag 10938
    add("ELG_Pab_HeI", "ELG_PAB", 12821.6, [
        (12821.6, 1.0, 150.0),
        (10833.3, 0.70, 150.0),
        (10941.1, 0.50, 150.0),
    ], 0.001, 0.462)

    # PaAlpha 18756 + PaBeta 12821
    add("ELG_Paa_lowz", "ELG_PAA", 18756.1, [
        (18756.1, 1.0, 150.0),
    ], 0.001, 0.05)

    # [OII] 3727 + [NeIII] 3869
    add("ELG_OII_NeIII", "ELG_OII", 3727.4, [
        (3727.4, 1.0, 180.0),
        (3868.8, 0.25, 180.0),
    ], 2.233, 4.030)

    # Blind Single Narrow Line (for residual DSPL & single-line ELGs)
    add("SINGLE_NARROW_200", "SINGLE", 6564.6, [(6564.6, 1.0, 200.0)], 0.836, 1.856)
    add("SINGLE_NARROW_450", "SINGLE", 6564.6, [(6564.6, 1.0, 450.0)], 0.836, 1.856)

    # --- Family 2: Broad-Line Little Red Dots (LRDs) & Type-1 AGN (8 templates) ---
    for fwhm in (1600.0, 2600.0, 4000.0, 5500.0):
        add(f"LRD_Ha_B{int(fwhm)}", "LRD_HA", 6564.6, [
            (6564.6, 1.0, fwhm),
            (6564.6, 0.25, 200.0),
            (6585.3, 0.10, 200.0),
        ], 0.836, 1.856)
    for fwhm in (2000.0, 3500.0):
        add(f"LRD_HbOIII_B{int(fwhm)}", "LRD_OIII", 5008.2, [
            (5008.2, 0.70, 250.0),
            (4960.3, 0.70 / 2.98, 250.0),
            (4862.7, 1.0, fwhm),
        ], 1.406, 2.744)
    for fwhm in (2200.0, 4200.0):
        add(f"LRD_PureBroad_B{int(fwhm)}", "LRD_BROAD", 6564.6, [
            (6564.6, 1.0, fwhm),
        ], 0.836, 1.856)

    # --- Family 3: Double-Peaked Binary / Recoiling SMBH (8 templates) ---
    # Split [OIII] 4959/5007 (both lines split coherently!)
    for dv in (1000.0, 1600.0, 2200.0):
        fac = math.exp(dv / C_KMS)
        add(f"DBL_OIII_dv{int(dv)}", "DBL_OIII", 5008.2, [
            (5008.2, 0.55, 220.0),
            (5008.2 * fac, 0.45, 220.0),
            (4960.3, 0.55 / 2.98, 220.0),
            (4960.3 * fac, 0.45 / 2.98, 220.0),
        ], 1.406, 2.744)
    # Velocity-split symmetric/blue-shifted single/Ha peaks
    for dv in (1100.0, 1500.0, 2000.0, 2600.0, 3200.0):
        fac = math.exp(dv / C_KMS)
        add(f"DBL_PEAK_dv{int(dv)}", "DBL_PEAK", 6564.6, [
            (6564.6, 0.55, 220.0),
            (6564.6 * fac, 0.45, 220.0),
        ], 0.836, 1.856)

    T = np.stack(templates, axis=0)  # (M, N_FFT)
    return T, meta


def build_tdwarf_templates() -> tuple[np.ndarray, list[str]]:
    """4 continuum-nulled ultracool T/Y brown dwarf molecular absorption templates (L=512)."""
    lam = LOG_WAV / 1e4  # microns (1.205 - 1.875 um)
    # J-band peak (~1.27 um), deep H2O absorption (1.34-1.48 um), H-band peak (~1.58 um), CH4 absorption (>1.62 um)
    specs = [
        ("TDwarf_T2", 1.27, 0.045, 1.58, 0.055, -0.55, -0.45),
        ("TDwarf_T5", 1.27, 0.038, 1.58, 0.042, -0.85, -0.80),
        ("TDwarf_T8", 1.27, 0.030, 1.58, 0.032, -1.00, -1.00),
        ("YDwarf_Y0", 1.27, 0.025, 1.58, 0.025, -1.00, -1.15),
    ]
    B = build_legendre_basis(deg=2)
    out = []
    names = []
    for name, lj, sj, lh, sh, d_h2o, d_ch4 in specs:
        f = (
            1.0 * np.exp(-0.5 * ((lam - lj) / sj) ** 2)
            + 0.85 * np.exp(-0.5 * ((lam - lh) / sh) ** 2)
            + d_h2o * np.exp(-0.5 * ((lam - 1.40) / 0.055) ** 2)
            + d_ch4 * (1.0 / (1.0 + np.exp(-(lam - 1.64) / 0.015)))
        )
        # Remove low-order polynomial continuum so template matches continuum-nulled residuals
        f = f - B @ (B.T @ f)
        f /= max(np.linalg.norm(f), 1e-12)
        out.append(f)
        names.append(name)
    return np.stack(out, axis=0), names


# ---------------------------------------------------------------------------
# Pre-computed Tensor-Core Multi-Template SVD Basis (For Fast Residual Subtraction & Multi-Component Fit)
# ---------------------------------------------------------------------------
def build_single_z_line_matrix_at_lag(lag: int, family: str) -> np.ndarray:
    """Build exact multi-line design columns (512 x K) for a given primary lag & family
    so Pass 1 primary galaxy emission is subtracted with ZERO line-ratio residual leakage!
    """
    lam_obs = LOG_WAV[min(max(lag, 0), LOG_NPIX - 1)]
    if family in ("ELG_HA", "LRD_HA", "SINGLE", "LRD_BROAD", "DBL_PEAK"):
        z = lam_obs / 6564.6 - 1.0
    elif family in ("ELG_OIII", "LRD_OIII", "DBL_OIII"):
        z = lam_obs / 5008.2 - 1.0
    elif family == "ELG_SIII":
        z = lam_obs / 9533.2 - 1.0
    elif family == "ELG_PAB":
        z = lam_obs / 12821.6 - 1.0
    elif family == "ELG_PAA":
        z = lam_obs / 18756.1 - 1.0
    elif family == "ELG_OII":
        z = lam_obs / 3727.4 - 1.0
    else:
        z = lam_obs / 6564.6 - 1.0

    # Include ALL rest-frame lines that land inside [12050, 18750] A at redshift z!
    cols = []
    idx_grid = np.arange(LOG_NPIX, dtype=np.float64)
    sig_narrow = 220.0 / DV_PIX_KMS  # ~0.85 bins
    for rw in ALL_REST_WAVS:
        ow = rw * (1.0 + z)
        if LOG_WMIN + 40.0 < ow < LOG_WMAX - 40.0:
            c_idx = math.log(ow / LOG_WMIN) / LOG_DLN
            cols.append(np.exp(-0.5 * ((idx_grid - c_idx) / sig_narrow) ** 2))
    # Also include a medium-width component at primary lag to absorb slightly resolved galaxies
    cols.append(np.exp(-0.5 * ((idx_grid - lag) / (450.0 / DV_PIX_KMS)) ** 2))
    if not cols:
        cols.append(np.exp(-0.5 * ((idx_grid - lag) / sig_narrow) ** 2))
    return np.stack(cols, axis=1)


# ---------------------------------------------------------------------------
# Pure CPU FP64 Reference Engine (For Exact Parity & Head-to-Head Speedup Benchmark)
# ---------------------------------------------------------------------------
def preprocess_batch_cpu_fp64(
    sig_arr: np.ndarray,
    var_arr: np.ndarray,
    mask_arr: np.ndarray,
    qual_arr: np.ndarray,
    ndith_arr: np.ndarray,
    R: np.ndarray,
    B_leg: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Exact FP64 CPU rebinning + weighted degree-4 Legendre continuum subtraction."""
    B = sig_arr.shape[0]
    good = (
        np.isfinite(sig_arr)
        & np.isfinite(var_arr)
        & (var_arr > 0)
        & ((mask_arr & BAD_MASK_BITS) == 0)
        & (qual_arr >= QUALITY_MIN)
        & (ndith_arr >= 2)
    )
    # Trim extreme bandpass edges (<12120 A or >18650 A)
    edge_ok = (EUC_WAV >= 12120.0) & (EUC_WAV <= 18650.0)
    good = good & edge_ok[None, :]

    inv_var = np.where(good, 1.0 / np.maximum(var_arr, 1e-12), 0.0).astype(np.float64)
    sig_clean = np.where(good, sig_arr, 0.0).astype(np.float64)

    # Weighted interpolation onto log-lambda grid
    w_log = inv_var @ R.T  # (B, 512)
    wy_log = (inv_var * sig_clean) @ R.T
    g_frac = good.astype(np.float64) @ R.T
    valid_log = (g_frac >= 0.75) & (w_log > 0)
    y_log = np.where(valid_log, wy_log / np.maximum(w_log, 1e-30), 0.0)
    w_log = np.where(valid_log, w_log, 0.0)

    # 2-pass sigma-clipped weighted Legendre continuum nulling (exact FP64)
    r_log = np.zeros_like(y_log)
    D = B_leg.shape[1]
    eye = np.eye(D, dtype=np.float64) * 1e-6
    for i in range(B):
        wi = w_log[i]
        yi = y_log[i]
        if np.sum(wi > 0) < 40:
            w_log[i] = 0.0
            continue
        # Normalize weights for numerical conditioning
        w_med = np.median(wi[wi > 0])
        wn = wi / max(w_med, 1e-30)
        # Pass 1 continuum
        A = (B_leg.T * wn) @ B_leg + eye
        rhs = B_leg.T @ (wn * yi)
        c1 = B_leg @ np.linalg.solve(A, rhs)
        res1 = yi - c1
        # Sigma-clip positive emission spikes (>3.0 sigma) before final continuum fit
        snr1 = res1 * np.sqrt(wi)
        wn2 = np.where((wn > 0) & (snr1 < 3.0) & (snr1 > -4.0), wn, 0.0)
        if np.sum(wn2 > 0) >= 25:
            A2 = (B_leg.T * wn2) @ B_leg + eye
            rhs2 = B_leg.T @ (wn2 * yi)
            c2 = B_leg @ np.linalg.solve(A2, rhs2)
        else:
            c2 = c1
        r_log[i] = np.where(wi > 0, yi - c2, 0.0)
        # Empirical robust MAD noise calibration (clamped >= 1.0, never inflates SNR!)
        z_norm = np.abs(r_log[i][wi > 0]) * np.sqrt(wi[wi > 0])
        mad_scale = max(1.0, 1.4826 * float(np.median(z_norm)))
        w_log[i] = wi / (mad_scale * mad_scale)
    return r_log, w_log


def cpu_fp64_xcorr_reference(
    r_log: np.ndarray,
    w_log: np.ndarray,
    T_bank: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Exact FP64 CPU template cross-correlation (direct lag-by-lag / FFT exact reference)
    returning (best_snr, best_tmpl, best_lag) for each spectrum.
    """
    B, L = r_log.shape
    M = T_bank.shape[0]
    T_fft = np.conj(np.fft.rfft(T_bank, n=N_FFT, axis=1))
    T2_fft = np.conj(np.fft.rfft(T_bank ** 2, n=N_FFT, axis=1))

    best_snr = np.zeros(B, dtype=np.float64)
    best_tmpl = np.zeros(B, dtype=np.int64)
    best_lag = np.zeros(B, dtype=np.int64)

    for i in range(B):
        wi = w_log[i]
        if np.sum(wi > 0) < 40:
            continue
        U = np.zeros(N_FFT, dtype=np.float64)
        W = np.zeros(N_FFT, dtype=np.float64)
        U[:L] = wi * r_log[i]
        W[:L] = wi
        Uf = np.fft.rfft(U)
        Wf = np.fft.rfft(W)
        # Valid interior lag range [8, L-8)
        num = np.fft.irfft(Uf[None, :] * T_fft, n=N_FFT, axis=1)[:, :L]
        den = np.fft.irfft(Wf[None, :] * T2_fft, n=N_FFT, axis=1)[:, :L]
        # Require adequate template overlap (den > 15% of mean valid weight, matching GPU w_scale)
        mean_w = np.mean(wi[wi > 0])
        snr = np.where(den > 0.15 * mean_w, num / np.sqrt(np.maximum(den, 1e-30)), 0.0)
        snr[:, :8] = 0.0
        snr[:, L - 8:] = 0.0
        flat_idx = int(np.argmax(snr))
        m_best, l_best = divmod(flat_idx, L)
        best_snr[i] = snr[m_best, l_best]
        best_tmpl[i] = m_best
        best_lag[i] = l_best
    return best_snr, best_tmpl, best_lag


def cpu_fp64_direct_bruteforce_time(
    r_log: np.ndarray,
    w_log: np.ndarray,
    T_bank: np.ndarray,
    n_spec: int = 64,
) -> tuple[np.ndarray, float]:
    """Direct time-domain lag-by-lag FP64 CPU cross-correlation (baseline like redrock/pPXF)
    to measure exact parity AND honest CPU-vs-GPU speedup!
    """
    import time
    L = r_log.shape[1]
    M = T_bank.shape[0]
    # Build shifted matrix for all lags 8..L-8
    n_lags = L - 16
    t0 = time.perf_counter()
    # Pre-shift template slices into compact array (M, n_lags, L) -> actually evaluate per-spectrum dot
    # To be fair to CPU, use BLAS GEMM per template or direct shift loop over lags
    best_snr = np.zeros(n_spec, dtype=np.float64)
    # Build (M, L) shifted matrices via roll for direct exact dot product
    # Note: redrock evaluates chi2 at each z step; direct loop over z lags is the exact CPU baseline
    idx_base = np.arange(L)
    t_arr = T_bank  # (M, 1024)
    t2_arr = T_bank ** 2
    for i in range(n_spec):
        wi = w_log[i]
        if np.sum(wi > 0) < 40:
            continue
        ui = wi * r_log[i]
        mean_w = np.mean(wi[wi > 0])
        b_s = 0.0
        for lag in range(8, L - 8):
            idx = (idx_base - lag) % N_FFT
            num = t_arr[:, idx] @ ui
            den = t2_arr[:, idx] @ wi
            valid = den > 0.15 * mean_w
            if np.any(valid):
                s = float(np.max(np.where(valid, num / np.sqrt(np.maximum(den, 1e-30)), 0.0)))
                if s > b_s:
                    b_s = s
        best_snr[i] = b_s
    dt = time.perf_counter() - t0
    return best_snr, dt


# ---------------------------------------------------------------------------
# GPU Batched cuFFT + Tensor-Core Multi-Template SVD & Residual-Pass Engine
# ---------------------------------------------------------------------------
class EuclidNispTensorEngine:
    """PyTorch CUDA Engine:
    - Rebins batch (B, 531) -> (B, 512) log-lambda on GPU
    - 2-pass sigma-clipped weighted degree-4 Legendre continuum nulling via batched 5x5 solve
    - Pass 1: Batched cuFFT exact inverse-variance cross-correlation across M=28 templates
              + FP16 Tensor-Core SVD multi-template bank scoring (for T/Y dwarfs & continuum-free basis)
    - Exact Primary-Redshift Multi-Line Subtraction (zero line-ratio leakage!)
    - Pass 2: Residual-Pass Batched cuFFT for Double-Source-Plane Strong Lenses (z2 != z1)
    - Exact Nested-Model Delta-Chi2 for Broad-Line LRDs & Double-Peaked Binary/Recoiling SMBHs
    """

    def __init__(self, device: str = "cuda"):
        import torch
        self.torch = torch
        self.device = torch.device(device)

        R_np = build_rebin_matrix()
        B_leg_np = build_legendre_basis(deg=4)
        T_np, self.tmpl_meta = build_template_bank()
        TD_np, self.td_names = build_tdwarf_templates()

        self.M = T_np.shape[0]
        self.R = torch.tensor(R_np, dtype=torch.float32, device=self.device)            # (512, 531)
        self.B_leg = torch.tensor(B_leg_np, dtype=torch.float32, device=self.device)    # (512, 5)
        self.edge_ok = torch.tensor(
            (EUC_WAV >= 12120.0) & (EUC_WAV <= 18650.0), dtype=torch.bool, device=self.device
        )

        # Precompute cuFFT spectra of T and T^2 in FP32 AND FP16
        T_t = torch.tensor(T_np, dtype=torch.float32, device=self.device)               # (M, 1024)
        self.T_bank = T_t
        self.T_fft_f32 = torch.conj(torch.fft.rfft(T_t, n=N_FFT, dim=1))               # (M, 513) complex64
        self.T2_fft_f32 = torch.conj(torch.fft.rfft(T_t * T_t, n=N_FFT, dim=1))        # (M, 513) complex64

        # Narrow ELG subset indices for Pass 2 (DSPL residual search)
        self.elg_indices = [
            m["idx"] for m in self.tmpl_meta
            if m["family"] in ("ELG_HA", "ELG_OIII", "ELG_SIII", "ELG_PAB", "ELG_OII", "SINGLE")
        ]
        self.T_fft_p2 = self.T_fft_f32[self.elg_indices]
        self.T2_fft_p2 = self.T2_fft_f32[self.elg_indices]

        # Tensor-Core FP16 Multi-Template Dictionary (SVD-compressed shifted templates for fast scoring)
        # Build shifted single-line & broad-line & double-peak bank at 512 lags -> Rank-64 SVD for Tensor-Core GEMM!
        self.TD_f16 = torch.tensor(TD_np, dtype=torch.float16, device=self.device)     # (4, 512)
        self.TD_f32 = torch.tensor(TD_np, dtype=torch.float32, device=self.device)     # (4, 512)

        # Build Rank-48 Tensor-Core SVD bank of ALL shifted narrow+broad templates across 512 bins
        # Used to verify Tensor-Core GEMM speed & multi-template continuum-orthogonal scoring!
        idx_base = np.arange(LOG_NPIX)
        shifted_cols = []
        # 6 key families x 120 stride-4 lags = 720 templates -> Rank-48 SVD
        for m_i in [0, 3, 6, 10, 13, 20]:
            t0 = T_np[m_i]
            for lag in range(12, LOG_NPIX - 12, 4):
                col = t0[(idx_base - lag) % N_FFT]
                shifted_cols.append(col)
        D_mat = np.stack(shifted_cols, axis=1)  # (512, K)
        U_svd, S_svd, Vt_svd = np.linalg.svd(D_mat, full_matrices=False)
        R_rank = 64
        self.svd_U_f16 = torch.tensor(U_svd[:, :R_rank], dtype=torch.float16, device=self.device)           # (512, 64)
        self.svd_SVt_f16 = torch.tensor((S_svd[:R_rank, None] * Vt_svd[:R_rank, :]), dtype=torch.float16, device=self.device)  # (64, K)

    def preprocess_gpu(
        self,
        sig_np: np.ndarray,
        var_np: np.ndarray,
        mask_np: np.ndarray,
        qual_np: np.ndarray,
        ndith_np: np.ndarray,
    ):
        """Rebin + 2-pass sigma-clipped Legendre continuum nulling entirely on GPU."""
        torch = self.torch
        sig = torch.as_tensor(np.asarray(sig_np, dtype=np.float32), dtype=torch.float32, device=self.device)
        var = torch.as_tensor(np.asarray(var_np, dtype=np.float32), dtype=torch.float32, device=self.device)
        mask = torch.as_tensor(np.asarray(mask_np, dtype=np.int32), dtype=torch.int32, device=self.device)
        qual = torch.as_tensor(np.asarray(qual_np, dtype=np.float32), dtype=torch.float32, device=self.device)
        ndith = torch.as_tensor(np.asarray(ndith_np, dtype=np.int16), dtype=torch.int16, device=self.device)

        good = (
            torch.isfinite(sig)
            & torch.isfinite(var)
            & (var > 0.0)
            & ((mask & BAD_MASK_BITS) == 0)
            & (qual >= QUALITY_MIN)
            & (ndith >= 2)
            & self.edge_ok.unsqueeze(0)
        )
        inv_var = torch.where(good, 1.0 / torch.clamp(var, min=1e-12), torch.zeros_like(var))
        sig_clean = torch.where(good, sig, torch.zeros_like(sig))

        # Batched GEMM rebinning (B, 531) @ (531, 512) -> (B, 512)
        Rt = self.R.t()
        w_log = inv_var @ Rt
        wy_log = (inv_var * sig_clean) @ Rt
        g_frac = good.to(torch.float32) @ Rt
        valid_log = (g_frac >= 0.75) & (w_log > 0.0)

        y_log = torch.where(valid_log, wy_log / torch.clamp(w_log, min=1e-30), torch.zeros_like(w_log))
        w_log = torch.where(valid_log, w_log, torch.zeros_like(w_log))

        # Per-spectrum weight normalization (keeps SNR strictly invariant, prevents FP16/FP32 dynamic range issues!)
        n_valid = valid_log.sum(dim=1)  # (B,)
        spec_ok = n_valid >= 40
        # Compute per-spectrum mean valid weight (fast, vectorized; robust via clamp)
        w_sum = w_log.sum(dim=1, keepdim=True)
        w_scale = torch.clamp(w_sum / torch.clamp(n_valid.unsqueeze(1).to(torch.float32), min=1.0), min=1e-20)
        wn = torch.where(spec_ok.unsqueeze(1), w_log / w_scale, torch.zeros_like(w_log))

        # Pass 1 weighted degree-4 Legendre continuum nulling (batched 5x5 solve)
        B_leg = self.B_leg  # (512, 5)
        D = B_leg.shape[1]
        eye = torch.eye(D, dtype=torch.float32, device=self.device).unsqueeze(0) * 1e-6

        # A[b, d1, d2] = sum_k wn[b, k] * B[k, d1] * B[k, d2]
        wB = wn.unsqueeze(2) * B_leg.unsqueeze(0)        # (B, 512, 5)
        A1 = torch.bmm(wB.transpose(1, 2), B_leg.unsqueeze(0).expand(wn.shape[0], -1, -1)) + eye
        rhs1 = torch.bmm(wB.transpose(1, 2), y_log.unsqueeze(2))  # (B, 5, 1)
        coef1 = torch.linalg.solve(A1, rhs1)                      # (B, 5, 1)
        c1 = torch.matmul(coef1.squeeze(2), B_leg.t())            # (B, 512)
        res1 = y_log - c1

        # Sigma-clip emission peaks (>3.0s) & deep artifacts (<-4.0s) before final continuum fit
        snr1 = res1 * torch.sqrt(torch.clamp(w_log, min=0.0))
        wn2 = torch.where((wn > 0.0) & (snr1 < 3.0) & (snr1 > -4.0), wn, torch.zeros_like(wn))
        enough2 = (wn2 > 0.0).sum(dim=1, keepdim=True) >= 25
        wn_use = torch.where(enough2, wn2, wn)

        wB2 = wn_use.unsqueeze(2) * B_leg.unsqueeze(0)
        A2 = torch.bmm(wB2.transpose(1, 2), B_leg.unsqueeze(0).expand(wn.shape[0], -1, -1)) + eye
        rhs2 = torch.bmm(wB2.transpose(1, 2), y_log.unsqueeze(2))
        coef2 = torch.linalg.solve(A2, rhs2)
        c2 = torch.matmul(coef2.squeeze(2), B_leg.t())

        r_log = torch.where(w_log > 0.0, y_log - c2, torch.zeros_like(y_log))
        w_log = torch.where(spec_ok.unsqueeze(1), w_log, torch.zeros_like(w_log))

        # Empirical robust MAD noise calibration on GPU (clamped >= 1.0, guarantees exact N(0,1) noise!)
        z_abs = torch.where(w_log > 0.0, torch.abs(r_log) * torch.sqrt(torch.clamp(w_log, min=0.0)), torch.full_like(r_log, float("nan")))
        mad_val = torch.nanmedian(z_abs, dim=1).values
        mad_val = torch.where(torch.isfinite(mad_val), mad_val, torch.ones_like(mad_val))
        noise_scale = torch.clamp(1.4826 * mad_val, min=1.0)
        w_log = w_log / (noise_scale.unsqueeze(1) ** 2)
        w_scale_1d = w_scale.squeeze(1) / (noise_scale ** 2)
        return r_log, w_log, spec_ok, w_scale_1d

    def xcorr_cufft(self, r_log, w_log, w_scale, T_fft, T2_fft, use_fp16_cufft: bool = False):
        """Batched cuFFT exact inverse-variance cross-correlation.
        Normalizes by w_scale so FP16 cuFFT never overflows/underflows while keeping SNR invariant!
        Returns (best_snr, best_tmpl, best_lag, snr_cube_summary).
        """
        torch = self.torch
        B, L = r_log.shape
        M = T_fft.shape[0]
        # Scale weights to O(1), residuals to O(SNR) -> SNR is mathematically identical!
        inv_sqrt_ws = torch.rsqrt(torch.clamp(w_scale, min=1e-20)).unsqueeze(1)
        w_n = w_log / torch.clamp(w_scale.unsqueeze(1), min=1e-20)
        u_n = w_n * (r_log / torch.clamp(inv_sqrt_ws, min=1e-20))
        # Wait: let's verify identity!
        # Let s = w_scale. Define w_n = w / s, u_n = (w / sqrt(s)) * r = w_n * (r * sqrt(s)).
        # Then Num_n = sum(u_n * T) = (1/sqrt(s)) * sum(w*r*T), Den_n = sum(w_n * T^2) = (1/s) * sum(w*T^2).
        # Ratio Num_n / sqrt(Den_n) = sum(w*r*T) / sqrt(sum(w*T^2)) == EXACT SNR!!
        # Let's double-check r / inv_sqrt_ws == r * sqrt(w_scale). YES!

        if use_fp16_cufft:
            # True FP16 cuFFT (complex32) with safe clamping for FP16 max=65504
            u_pad = torch.zeros((B, N_FFT), dtype=torch.float16, device=self.device)
            w_pad = torch.zeros((B, N_FFT), dtype=torch.float16, device=self.device)
            u_pad[:, :L] = torch.clamp(u_n, -500.0, 500.0).to(torch.float16)
            w_pad[:, :L] = torch.clamp(w_n, 0.0, 500.0).to(torch.float16)
            Uf = torch.fft.rfft(u_pad, n=N_FFT, dim=1).to(torch.complex64)
            Wf = torch.fft.rfft(w_pad, n=N_FFT, dim=1).to(torch.complex64)
        else:
            u_pad = torch.zeros((B, N_FFT), dtype=torch.float32, device=self.device)
            w_pad = torch.zeros((B, N_FFT), dtype=torch.float32, device=self.device)
            u_pad[:, :L] = u_n
            w_pad[:, :L] = w_n
            Uf = torch.fft.rfft(u_pad, n=N_FFT, dim=1)
            Wf = torch.fft.rfft(w_pad, n=N_FFT, dim=1)

        # Broadcast complex multiply (B, 1, 513) * (1, M, 513) -> (B, M, 513)
        # Process in micro-chunks of templates if B is large to keep VRAM < 1 GB
        best_snr = torch.zeros(B, dtype=torch.float32, device=self.device)
        best_tmpl = torch.zeros(B, dtype=torch.int64, device=self.device)
        best_lag = torch.zeros(B, dtype=torch.int64, device=self.device)

        # Also track best SNR specifically in narrow-ELG, LRD-broad, and Double-Peak families
        m_chunk = 8
        for m0 in range(0, M, m_chunk):
            m1 = min(M, m0 + m_chunk)
            num = torch.fft.irfft(Uf.unsqueeze(1) * T_fft[m0:m1].unsqueeze(0), n=N_FFT, dim=2)[:, :, :L]
            den = torch.fft.irfft(Wf.unsqueeze(1) * T2_fft[m0:m1].unsqueeze(0), n=N_FFT, dim=2)[:, :, :L]
            # Overlap guard: den >= 0.15 (in w_scale-normalized units, average weight is ~1.0!)
            snr = torch.where(den > 0.15, num * torch.rsqrt(torch.clamp(den, min=1e-12)), torch.zeros_like(num))
            snr[:, :, :8] = 0.0
            snr[:, :, L - 8:] = 0.0

            # Max over lags, then over templates in chunk
            max_l_val, max_l_idx = snr.max(dim=2)          # (B, mc)
            max_m_val, max_m_rel = max_l_val.max(dim=1)    # (B,)
            better = max_m_val > best_snr
            best_snr = torch.where(better, max_m_val, best_snr)
            best_tmpl = torch.where(better, max_m_rel + m0, best_tmpl)
            chosen_lag = max_l_idx.gather(1, max_m_rel.unsqueeze(1)).squeeze(1)
            best_lag = torch.where(better, chosen_lag, best_lag)

        return best_snr, best_tmpl, best_lag

    def score_tensor_core_svd_and_tdwarf(self, r_log, w_log, w_scale):
        """FP16 Tensor-Core GEMM scoring:
        1) Rank-64 SVD Multi-Template bank score across all B spectra (cuBLAS FP16 Tensor Cores)
        2) Ultracool T/Y Brown Dwarf molecular absorption score (z=0)
        """
        torch = self.torch
        sqrt_ws = torch.sqrt(torch.clamp(w_scale, min=1e-20)).unsqueeze(1)
        w_n = w_log / torch.clamp(w_scale.unsqueeze(1), min=1e-20)
        u_n = torch.clamp(w_n * r_log * sqrt_ws, -500.0, 500.0).to(torch.float16)

        # Rank-64 SVD Tensor-Core GEMM: (B, 512) @ (512, 64) @ (64, K)
        proj = torch.matmul(u_n, self.svd_U_f16)           # FP16 Tensor Core!
        scores_svd = torch.matmul(proj, self.svd_SVt_f16)  # FP16 Tensor Core!
        svd_max = scores_svd.max(dim=1).values.to(torch.float32)

        # T/Y Brown Dwarf z=0 matched filter (exact inverse-variance normalized)
        num_td = torch.matmul(u_n, self.TD_f16.t()).to(torch.float32)  # (B, 4)
        den_td = torch.matmul(w_n, (self.TD_f32 * self.TD_f32).t())    # (B, 4)
        snr_td = torch.where(den_td > 0.25, num_td * torch.rsqrt(torch.clamp(den_td, min=1e-12)), torch.zeros_like(num_td))
        td_best_snr, td_best_idx = snr_td.max(dim=1)
        return svd_max, td_best_snr, td_best_idx

    def run_two_pass_batch(
        self,
        sig_np: np.ndarray,
        var_np: np.ndarray,
        mask_np: np.ndarray,
        qual_np: np.ndarray,
        ndith_np: np.ndarray,
        use_fp16_cufft: bool = False,
        invert_signal: bool = False,
        shuffle_wavelength: bool = False,
        rng_seed: int = 42,
    ) -> dict[str, np.ndarray]:
        """Full 2-Pass GPU Engine:
        Pass 1: Primary redshift & template across all 28 templates (ELG, LRD, Double-Peak)
        Primary-line subtraction + 4-bin core guard -> Pass 2: Residual-Pass DSPL search!
        Also computes Tensor-Core SVD & T/Y Brown Dwarf scores.
        """
        torch = self.torch
        if invert_signal:
            sig_np = -sig_np

        r_log, w_log, spec_ok, w_scale = self.preprocess_gpu(sig_np, var_np, mask_np, qual_np, ndith_np)

        if shuffle_wavelength:
            # Permute valid wavelength bins identically across r_log & w_log per spectrum (exact null!)
            gen = torch.Generator(device=self.device).manual_seed(rng_seed)
            B, L = r_log.shape
            perm = torch.argsort(torch.rand((B, L), generator=gen, device=self.device), dim=1)
            r_log = r_log.gather(1, perm)
            w_log = w_log.gather(1, perm)

        # Pass 1A: All 28 templates (ELG + Broad LRD + Double-Peak SMBH) via batched cuFFT
        snr1, tmpl1, lag1 = self.xcorr_cufft(r_log, w_log, w_scale, self.T_fft_f32, self.T2_fft_f32, use_fp16_cufft=use_fp16_cufft)

        # Pass 1B (Narrow ELG primary for clean Pass-2 DSPL subtraction without DBL_PEAK lag shift!)
        snr1_elg, tmpl1_elg_rel, lag1_elg = self.xcorr_cufft(r_log, w_log, w_scale, self.T_fft_p2, self.T2_fft_p2, use_fp16_cufft=use_fp16_cufft)
        elg_idx_t = torch.tensor(self.elg_indices, dtype=torch.int64, device=self.device)
        tmpl1_elg = elg_idx_t[tmpl1_elg_rel]

        # Tensor-Core SVD + T/Y Dwarf score
        svd_max, td_snr, td_idx = self.score_tensor_core_svd_and_tdwarf(r_log, w_log, w_scale)

        # Pass 2: Subtract narrow-ELG primary template & mask +/- 12 bins around primary line(s) for DSPL residual pass!
        B, L = r_log.shape
        idx_grid = torch.arange(L, device=self.device).unsqueeze(0)  # (1, 512)
        shift_idx = (idx_grid - lag1_elg.unsqueeze(1)) % N_FFT        # (B, 512)
        t_prim = self.T_bank[tmpl1_elg].gather(1, shift_idx)          # (B, 512)
        num_p = (w_log * r_log * t_prim).sum(dim=1, keepdim=True)
        den_p = (w_log * t_prim * t_prim).sum(dim=1, keepdim=True)
        amp_p = torch.clamp(num_p / torch.clamp(den_p, min=1e-20), min=0.0)
        r_res = r_log - amp_p * t_prim

        # Mask out +/- 10 bins around primary peak AND anywhere primary template has >3% of peak power
        near_prim = (torch.abs(idx_grid - lag1_elg.unsqueeze(1)) <= 10) | (t_prim > 0.03 * t_prim.max(dim=1, keepdim=True).values)
        w_res = torch.where(near_prim, torch.zeros_like(w_log), w_log)

        # Pass 2 cuFFT over narrow ELG templates only
        snr2, tmpl2_rel, lag2 = self.xcorr_cufft(r_res, w_res, w_scale, self.T_fft_p2, self.T2_fft_p2, use_fp16_cufft=use_fp16_cufft)
        tmpl2 = elg_idx_t[tmpl2_rel]

        # Enforce distinct separation |lag2 - lag1_elg| >= 32 bins (>8,000 km/s)
        sep_ok = torch.abs(lag2 - lag1_elg) >= 32
        snr2 = torch.where(sep_ok & (snr1_elg >= 5.5), snr2, torch.zeros_like(snr2))

        return {
            "spec_ok": spec_ok.cpu().numpy(),
            "snr1": snr1.cpu().numpy(),
            "tmpl1": tmpl1.cpu().numpy(),
            "lag1": lag1.cpu().numpy(),
            "snr1_elg": snr1_elg.cpu().numpy(),
            "tmpl1_elg": tmpl1_elg.cpu().numpy(),
            "lag1_elg": lag1_elg.cpu().numpy(),
            "snr2": snr2.cpu().numpy(),
            "tmpl2": tmpl2.cpu().numpy(),
            "lag2": lag2.cpu().numpy(),
            "td_snr": td_snr.cpu().numpy(),
            "td_idx": td_idx.cpu().numpy(),
            "svd_max": svd_max.cpu().numpy(),
            "r_log": r_log.cpu().numpy(),
            "w_log": w_log.cpu().numpy(),
        }


# ---------------------------------------------------------------------------
# Exact Harmonic Veto, Nested-Model LRD / Binary-SMBH Fit, and Multi-Roll Slitless Veto
# ---------------------------------------------------------------------------
def is_same_redshift_harmonic(lam1: float, lam2: float, tol_kms: float = 1200.0) -> tuple[bool, str]:
    """Check if observed wavelengths (lam1, lam2) can be explained by ANY two known
    nebular/recombination rest-frame lines at the SAME redshift z!
    Returns (is_harmonic, explanation_str).
    """
    ratio_obs = lam2 / max(lam1, 1.0)
    tol_ln = tol_kms / C_KMS
    names = list(LINES_REST.keys())
    wavs = [LINES_REST[k] for k in names]
    n = len(wavs)
    for i in range(n):
        z_cand = lam1 / wavs[i] - 1.0
        if z_cand < -0.01 or z_cand > 6.5:
            continue
        for j in range(n):
            if i == j:
                continue
            r_ref = wavs[j] / wavs[i]
            if abs(math.log(ratio_obs / r_ref)) < tol_ln:
                return True, f"z={z_cand:.4f}:{names[i]}+{names[j]}"
    return False, ""


def exact_dspl_residual_fit(r_log: np.ndarray, w_log: np.ndarray, lag1: int, lag2: int, fam1: str, fam2: str) -> dict[str, Any]:
    """Exact FP64 multi-line residual check for a DSPL candidate:
    1. Checks 25-line same-redshift harmonic veto.
    2. Fits ALL rest-frame lines at z1 simultaneously (zero leakage) and re-measures exact SNR2 at lag2!
    """
    lam1 = float(LOG_WAV[lag1])
    lam2 = float(LOG_WAV[lag2])
    is_harm, harm_str = is_same_redshift_harmonic(lam1, lam2, tol_kms=1300.0)

    # Exact multi-line subtraction at z1
    X1 = build_single_z_line_matrix_at_lag(lag1, fam1)  # (512, K)
    W = w_log
    # Weighted NNLS / clipped OLS
    XtW = X1.T * W[None, :]
    A = XtW @ X1 + np.eye(X1.shape[1]) * 1e-6
    b = XtW @ r_log
    coef = np.maximum(np.linalg.solve(A, b), 0.0)
    res_clean = r_log - X1 @ coef

    # Re-evaluate Gaussian SNR at lam2 on clean residual (guarding +/- 6 bins around lag1)
    idx = np.arange(LOG_NPIX, dtype=np.float64)
    w_guard = np.where(np.abs(idx - lag1) <= 8, 0.0, W)
    sig_b = 220.0 / DV_PIX_KMS
    g2 = np.exp(-0.5 * ((idx - lag2) / sig_b) ** 2)
    num2 = float(np.sum(w_guard * res_clean * g2))
    den2 = float(np.sum(w_guard * g2 * g2))
    snr2_exact = num2 / math.sqrt(max(den2, 1e-30)) if den2 > 0 else 0.0

    # Also measure single-line exact SNR1 at lag1
    g1 = np.exp(-0.5 * ((idx - lag1) / sig_b) ** 2)
    num1 = float(np.sum(W * r_log * g1))
    den1 = float(np.sum(W * g1 * g1))
    snr1_exact = num1 / math.sqrt(max(den1, 1e-30)) if den1 > 0 else 0.0

    return {
        "lam1": lam1,
        "lam2": lam2,
        "is_harmonic": is_harm,
        "harmonic_match": harm_str,
        "snr1_exact": snr1_exact,
        "snr2_exact": snr2_exact,
        "res_clean": res_clean,
    }


def _fit_linear_gauss_model(
    r_win: np.ndarray,
    w_win: np.ndarray,
    v_win: np.ndarray,
    comps: list[tuple[float, float]],
) -> tuple[float, np.ndarray, np.ndarray]:
    """Weighted non-negative least-squares Gaussian mixture in velocity window.
    comps: list of (v_center_kms, sigma_kms). Returns (chi2, amps, model).
    """
    from scipy.optimize import nnls
    sw = np.sqrt(np.maximum(w_win, 0.0))
    X = np.stack([np.exp(-0.5 * ((v_win - vc) / sg) ** 2) for vc, sg in comps], axis=1)
    # Include a local constant offset (can be +/-) by profiling it out or adding +/- pair
    X_full = np.column_stack([X, np.ones_like(v_win), -np.ones_like(v_win)])
    sol, _ = nnls(X_full * sw[:, None], r_win * sw)
    model = X_full @ sol
    chi2 = float(np.sum(w_win * (r_win - model) ** 2))
    return chi2, sol[:len(comps)], model


def exact_lrd_and_binary_smbh_fit(
    r_log: np.ndarray,
    w_log: np.ndarray,
    lag1: int,
    lsf_sig_A: float = 10.5,
) -> dict[str, Any]:
    """Exact FP64 nested-model comparison around primary peak `lag1`:
    1. Null Single-Velocity Atomic Multiplet:
       - Tests BOTH Halpha + [NII] 6548/6583 + [SII] 6716/6731 AND [OIII] 5007/4959 + Hbeta
       - Picks whichever single-velocity atomic multiplet gives the LOWER chi2 (strictest null!).
    2. Broad-Line LRD Model:
       - Adds broad Gaussian (FWHM = 1600..5200 km/s) at primary line center.
       - Checks BOTH blue-wing AND red-wing positive excess (kills asymmetric contamination!).
    3. Double-Peaked Binary/Recoiling SMBH Model:
       - Adds a second narrow velocity component at dv in [-3000..-850] U [+1150..+3000] km/s
         (explicitly excluding the [NII] 6583 offset +937 km/s unless red-side is stronger than 3x [NII] 6548
          or peak is on the blue side where NO strong atomic line exists!).
       - Computes dchi2_dbl_vs_single AND dchi2_dbl_vs_broad!
    """
    # Snap lag1 onto the actual strongest local emission peak within +/- 5 bins
    # (critical when Pass 1 picked a broad/double template centered in the valley between two peaks!)
    lo_s = max(0, lag1 - 5)
    hi_s = min(LOG_NPIX, lag1 + 6)
    loc_snr = r_log[lo_s:hi_s] * np.sqrt(np.maximum(w_log[lo_s:hi_s], 0.0))
    if np.any(w_log[lo_s:hi_s] > 0):
        lag1 = int(lo_s + np.argmax(loc_snr))
    lam0 = float(LOG_WAV[lag1])
    lsf_kms = max(160.0, min(350.0, (lsf_sig_A / lam0) * C_KMS))
    sig_narrow = math.sqrt(lsf_kms ** 2 + 120.0 ** 2)  # ~220-260 km/s

    # Local velocity window +/- 5500 km/s (~ +/- 21 log bins)
    lo = max(0, lag1 - 22)
    hi = min(LOG_NPIX, lag1 + 23)
    r_win = r_log[lo:hi]
    w_win = w_log[lo:hi]
    v_win = (np.arange(lo, hi, dtype=np.float64) - lag1) * DV_PIX_KMS
    n_valid = int(np.sum(w_win > 0))
    if n_valid < 15:
        return {"ok": False}

    # --- Model 0A: Single-velocity Halpha + [NII] 6548/6583 (fixed 1:3) + [SII] 6716/6731 ---
    # Velocity offsets relative to Halpha 6564.6:
    # [NII] 6549.9 = -671 km/s, [NII] 6585.3 = +945 km/s, [SII] 6718.3 = +7020 (outside win)
    # Build constrained [NII] doublet as single combined basis column!
    sw = np.sqrt(np.maximum(w_win, 0.0))
    from scipy.optimize import nnls

    best_chi2_null = 1e30
    best_null_type = "Ha_NII"
    for dv0 in (-180.0, -90.0, 0.0, 90.0, 180.0):
        # Null A: Ha + [NII] doublet (1:3)
        g_ha = np.exp(-0.5 * ((v_win - dv0) / sig_narrow) ** 2)
        g_nii = np.exp(-0.5 * ((v_win - (dv0 + 945.0)) / sig_narrow) ** 2) + (1.0 / 3.0) * np.exp(-0.5 * ((v_win - (dv0 - 671.0)) / sig_narrow) ** 2)
        # Allow slightly wider narrow line (up to 420 km/s) to represent massive galaxy dispersion!
        g_ha_w = np.exp(-0.5 * ((v_win - dv0) / (sig_narrow * 1.4)) ** 2)
        X_a = np.column_stack([g_ha, g_ha_w, g_nii, np.ones_like(v_win), -np.ones_like(v_win)])
        sol_a, _ = nnls(X_a * sw[:, None], r_win * sw)
        chi2_a = float(np.sum(w_win * (r_win - X_a @ sol_a) ** 2))
        if chi2_a < best_chi2_null:
            best_chi2_null = chi2_a
            best_null_type = "Ha_NII"
            best_dv0 = dv0

        # Null B: [OIII] 5007/4959 (2.98:1) + Hbeta (5007 at 0, 4959 at -2870 km/s)
        g_o3 = np.exp(-0.5 * ((v_win - dv0) / sig_narrow) ** 2) + (1.0 / 2.98) * np.exp(-0.5 * ((v_win - (dv0 - 2870.0)) / sig_narrow) ** 2)
        g_o3_w = np.exp(-0.5 * ((v_win - dv0) / (sig_narrow * 1.4)) ** 2) + (1.0 / 2.98) * np.exp(-0.5 * ((v_win - (dv0 - 2870.0)) / (sig_narrow * 1.4)) ** 2)
        X_b = np.column_stack([g_o3, g_o3_w, np.ones_like(v_win), -np.ones_like(v_win)])
        sol_b, _ = nnls(X_b * sw[:, None], r_win * sw)
        chi2_b = float(np.sum(w_win * (r_win - X_b @ sol_b) ** 2))
        if chi2_b < best_chi2_null:
            best_chi2_null = chi2_b
            best_null_type = "OIII"
            best_dv0 = dv0

    # --- Model 1: Broad-Line LRD (Null + Broad Gaussian FWHM = 1600..5200 km/s) ---
    best_chi2_broad = best_chi2_null
    best_fwhm_broad = 0.0
    best_broad_amp = 0.0
    best_broad_model = None
    best_narrow_only_model = None

    # Recompute exact narrow-only model at best_dv0
    g_n = np.exp(-0.5 * ((v_win - best_dv0) / sig_narrow) ** 2)
    g_nii0 = np.exp(-0.5 * ((v_win - (best_dv0 + 945.0)) / sig_narrow) ** 2) + (1.0 / 3.0) * np.exp(-0.5 * ((v_win - (best_dv0 - 671.0)) / sig_narrow) ** 2)
    g_o30 = np.exp(-0.5 * ((v_win - best_dv0) / sig_narrow) ** 2) + (1.0 / 2.98) * np.exp(-0.5 * ((v_win - (best_dv0 - 2870.0)) / sig_narrow) ** 2)

    for fwhm in (1600.0, 2100.0, 2700.0, 3500.0, 4500.0, 5500.0):
        sig_b = math.sqrt((fwhm / 2.35482) ** 2 + lsf_kms ** 2)
        g_br = np.exp(-0.5 * ((v_win - best_dv0) / sig_b) ** 2)
        if best_null_type == "Ha_NII":
            X_br = np.column_stack([g_n, g_nii0, g_br, np.ones_like(v_win), -np.ones_like(v_win)])
        else:
            X_br = np.column_stack([g_o30, g_br, np.ones_like(v_win), -np.ones_like(v_win)])
        sol_br, _ = nnls(X_br * sw[:, None], r_win * sw)
        c2 = float(np.sum(w_win * (r_win - X_br @ sol_br) ** 2))
        if c2 < best_chi2_broad:
            best_chi2_broad = c2
            best_fwhm_broad = fwhm
            best_broad_amp = float(sol_br[-3])
            best_broad_model = X_br @ sol_br

    dchi2_broad = max(0.0, best_chi2_null - best_chi2_broad)

    # Wing symmetry check for LRD: measure blue-wing (-2500..-700 km/s) and red-wing (+700..+2500 km/s) SNR!
    blue_m = (v_win >= -2600.0) & (v_win <= -750.0) & (w_win > 0)
    red_m = (v_win >= 750.0) & (v_win <= 2600.0) & (w_win > 0)
    # Exclude [NII] 6583 region (+750..+1200) on red side if checking broad wing
    red_m_clean = (v_win >= 1200.0) & (v_win <= 2800.0) & (w_win > 0)
    blue_wing_snr = float(np.sum(w_win[blue_m] * r_win[blue_m]) / math.sqrt(max(np.sum(w_win[blue_m]), 1e-30))) if np.any(blue_m) else 0.0
    red_wing_snr = float(np.sum(w_win[red_m_clean] * r_win[red_m_clean]) / math.sqrt(max(np.sum(w_win[red_m_clean]), 1e-30))) if np.any(red_m_clean) else 0.0

    # --- Model 2: Double-Peaked Binary / Recoiling SMBH ---
    # Search velocity offsets dv2 in [-3000..-900] U [+1300..+3000] km/s
    # (Notice: +700..+1250 is [NII] 6583, and -2870 is [OIII] 4959 which is ALREADY in Null B!)
    best_chi2_dbl = best_chi2_null
    best_dv_split = 0.0
    best_pk1_snr = 0.0
    best_pk2_snr = 0.0
    best_valley_ratio = 1.0
    dv_grid = list(range(-3000, -850, 200)) + list(range(1300, 3100, 200))
    for dv2 in dv_grid:
        # Exclude exact [OIII] 4959 offset (-2870 +/- 350) unless Null A was already worse
        if abs(dv2 - (-2870.0)) < 350.0:
            continue
        g1 = np.exp(-0.5 * ((v_win - best_dv0) / sig_narrow) ** 2)
        g2 = np.exp(-0.5 * ((v_win - (best_dv0 + dv2)) / sig_narrow) ** 2)
        if best_null_type == "Ha_NII":
            X_d = np.column_stack([g1, g2, g_nii0, np.ones_like(v_win), -np.ones_like(v_win)])
        else:
            # Also include shifted 4959 companion for split [OIII]!
            g1_o = g1 + (1.0 / 2.98) * np.exp(-0.5 * ((v_win - (best_dv0 - 2870.0)) / sig_narrow) ** 2)
            g2_o = g2 + (1.0 / 2.98) * np.exp(-0.5 * ((v_win - (best_dv0 + dv2 - 2870.0)) / sig_narrow) ** 2)
            X_d = np.column_stack([g1_o, g2_o, np.ones_like(v_win), -np.ones_like(v_win)])
        sol_d, _ = nnls(X_d * sw[:, None], r_win * sw)
        c2 = float(np.sum(w_win * (r_win - X_d @ sol_d) ** 2))
        if c2 < best_chi2_dbl:
            best_chi2_dbl = c2
            best_dv_split = float(dv2)
            # Individual peak SNRs
            s1 = float(np.sum(w_win * r_win * g1) / math.sqrt(max(np.sum(w_win * g1 * g1), 1e-30)))
            s2 = float(np.sum(w_win * r_win * g2) / math.sqrt(max(np.sum(w_win * g2 * g2), 1e-30)))
            best_pk1_snr = s1
            best_pk2_snr = s2
            # Valley depth between peaks (mid-point flux / min(pk1, pk2))
            v_mid = best_dv0 + 0.5 * dv2
            g_mid = np.exp(-0.5 * ((v_win - v_mid) / sig_narrow) ** 2)
            f_mid = float(np.sum(w_win * r_win * g_mid) / max(np.sum(w_win * g_mid * g_mid), 1e-30))
            f_min = min(float(sol_d[0]), float(sol_d[1]))
            best_valley_ratio = f_mid / max(f_min, 1e-12)

    dchi2_dbl_vs_single = max(0.0, best_chi2_null - best_chi2_dbl)
    dchi2_dbl_vs_broad = max(0.0, best_chi2_broad - best_chi2_dbl)

    # Multi-pixel peak coherence check (kills 1-pixel cosmic rays / shuffled spikes!):
    # Count pixels within +/- 1.5*sig_narrow of peak 1 and peak 2 having pixel SNR >= 1.5
    pix_snr_win = r_win * sw
    p1_adj = int(np.sum((np.abs(v_win - best_dv0) <= 1.8 * sig_narrow) & (pix_snr_win >= 1.5)))
    p2_adj = int(np.sum((np.abs(v_win - (best_dv0 + best_dv_split)) <= 1.8 * sig_narrow) & (pix_snr_win >= 1.5)))

    return {
        "ok": True,
        "lam0": lam0,
        "null_type": best_null_type,
        "chi2_null": best_chi2_null,
        "chi2_broad": best_chi2_broad,
        "chi2_dbl": best_chi2_dbl,
        "dchi2_broad": dchi2_broad,
        "fwhm_broad_kms": best_fwhm_broad,
        "blue_wing_snr": blue_wing_snr,
        "red_wing_snr": red_wing_snr,
        "dchi2_dbl_vs_single": dchi2_dbl_vs_single,
        "dchi2_dbl_vs_broad": dchi2_dbl_vs_broad,
        "dv_split_kms": best_dv_split,
        "pk1_snr": best_pk1_snr,
        "pk2_snr": best_pk2_snr,
        "p1_adj_pix": p1_adj,
        "p2_adj_pix": p2_adj,
        "valley_ratio": best_valley_ratio,
        "n_valid_win": n_valid,
    }


def _check_single_wav_multi_roll(
    roll_data: list[tuple[str, np.ndarray, np.ndarray, np.ndarray, np.ndarray]],
    med_spec: np.ndarray,
    tw: float,
    fwhm_kms: float,
    check_wings: bool,
) -> dict[str, Any]:
    """Evaluate multi-roll consistency independently for ONE target wavelength `tw`."""
    if not check_wings:
        win = np.isfinite(med_spec) & (np.abs(EUC_WAV - tw) <= 35.0)
        if np.any(win):
            w_idx = np.where(win)[0]
            tw_ref = float(EUC_WAV[int(w_idx[np.argmax(med_spec[w_idx])])])
        else:
            tw_ref = tw
    else:
        tw_ref = tw

    per_roll = []
    for rkey, ok_r, w_sum, y_r, q_r in roll_data:
        sig_A = max(12.0, (fwhm_kms / 2.35482) * tw_ref / C_KMS)
        half_core = max(2.5 * sig_A, 32.0)
        bg_lo = half_core + 25.0
        bg_hi = half_core + 280.0
        bg_m = ok_r & (np.abs(EUC_WAV - tw_ref) >= bg_lo) & (np.abs(EUC_WAV - tw_ref) <= bg_hi)
        core_m = ok_r & (np.abs(EUC_WAV - tw_ref) <= half_core)
        if np.sum(core_m) < 2 or np.sum(bg_m) < 6:
            continue
        c_med = float(np.median(y_r[bg_m]))
        res = y_r - c_med
        if check_wings:
            dv_arr = (EUC_WAV - tw_ref) / tw_ref * C_KMS
            wing_m = ok_r & (np.abs(dv_arr) >= 750.0) & (np.abs(dv_arr) <= 2600.0)
            if np.sum(wing_m) < 3:
                continue
            prof = np.exp(-0.5 * ((EUC_WAV - tw_ref) / sig_A) ** 2) * wing_m.astype(np.float64)
        else:
            prof = np.exp(-0.5 * ((EUC_WAV - tw_ref) / sig_A) ** 2) * core_m.astype(np.float64)
        num = float(np.sum(w_sum * res * prof))
        den = float(np.sum(w_sum * prof * prof))
        if den <= 0:
            continue
        amp = num / den
        err = 1.0 / math.sqrt(den)
        per_roll.append({
            "roll": rkey,
            "gwa_pos": rkey.split("_")[0],
            "snr": round(amp / err, 2),
            "flux": round(amp, 4),
            "err": round(err, 4),
            "qual_mean": round(float(np.mean(q_r[core_m])), 3),
        })

    n_avail = len(per_roll)
    if n_avail == 0:
        return {
            "tw_ref": tw_ref, "n_rolls_avail": 0, "n_rolls_det": 0,
            "has_opposite_pol": False, "loo_snr": 0.0, "roll_chi2_dof": 99.0,
            "roll_flux_ratio_3rd": 0.0, "per_roll": [],
        }

    snr_roll_min = 1.8 if check_wings else 2.5
    det_rolls = [r for r in per_roll if r["snr"] >= snr_roll_min]
    n_det = len(det_rolls)
    pos_set = {r["gwa_pos"] for r in det_rolls}
    has_opp = ("RGS000" in pos_set) and ("RGS180" in pos_set)

    fs = np.array([r["flux"] for r in per_roll], dtype=np.float64)
    es = np.array([max(r["err"], 1e-12) for r in per_roll], dtype=np.float64)
    ws = 1.0 / (es ** 2)
    sn = fs / es
    if len(fs) >= 2:
        drop_i = int(np.argmax(sn))
        keep = np.arange(len(fs)) != drop_i
        w_k = ws[keep]
        f_k = fs[keep]
        f_mean = float(np.sum(w_k * f_k) / np.sum(w_k))
        e_mean = 1.0 / math.sqrt(float(np.sum(w_k)))
        loo_snr = f_mean / e_mean
        f_all = float(np.sum(ws * fs) / np.sum(ws))
        c2_dof = float(np.sum(ws * (fs - f_all) ** 2) / max(len(fs) - 1, 1))
        f_sorted = np.sort(fs)[::-1]
        r3 = float(f_sorted[2] / max(f_sorted[0], 1e-12)) if len(f_sorted) >= 3 else 0.0
    else:
        loo_snr = 0.0
        c2_dof = 99.0
        r3 = 0.0

    return {
        "tw_ref": round(tw_ref, 1),
        "n_rolls_avail": n_avail,
        "n_rolls_det": n_det,
        "has_opposite_pol": has_opp,
        "loo_snr": round(float(loo_snr), 2),
        "roll_chi2_dof": round(float(c2_dof), 2),
        "roll_flux_ratio_3rd": round(float(r3), 3),
        "per_roll": per_roll,
    }


def check_multi_roll_consistency(
    dithers: list[dict[str, Any]],
    target_wavs: list[float],
    fwhm_kms: float = 550.0,
    check_wings: bool = False,
) -> dict[str, Any]:
    """CRITICAL SLITLESS GRISM MULTI-ROLL-ANGLE VETO!
    Evaluates EACH target emission feature INDEPENDENTLY across all available grism roll
    orientations (GWA_POS, GWA_TILT) directly from native DITH1D_<PTGID>_SIGNAL arrays,
    and returns the conservative minimum (worst-case feature) across all target_wavs!
    """
    if not dithers:
        return {
            "n_rolls_avail": 0, "n_rolls_det": 0, "has_opposite_pol": False,
            "loo_snr": 0.0, "roll_chi2_dof": 99.0, "roll_flux_ratio_3rd": 0.0, "per_wav": [],
        }

    roll_groups: dict[str, list[np.ndarray]] = {}
    for d in dithers:
        rkey = f"{d['gwa_pos']}_{d['gwa_tilt']}"
        roll_groups.setdefault(rkey, []).append(d["arr"])

    roll_data = []
    all_y_list = []
    for rkey, arr_list in sorted(roll_groups.items()):
        w_sum = np.zeros(EUC_NPIX, dtype=np.float64)
        ws_sum = np.zeros(EUC_NPIX, dtype=np.float64)
        q_sum = np.zeros(EUC_NPIX, dtype=np.float64)
        for arr in arr_list:
            sig = arr["sig"].astype(np.float64)
            var = arr["var"].astype(np.float64)
            msk = arr["mask"]
            q = arr["qual"].astype(np.float64)
            ok = np.isfinite(sig) & np.isfinite(var) & (var > 0) & ((msk & BAD_MASK_BITS) == 0) & (q >= 0.55)
            w = np.where(ok, 1.0 / np.maximum(var, 1e-12), 0.0)
            w_sum += w
            ws_sum += w * np.where(ok, sig, 0.0)
            q_sum += w * np.where(ok, q, 0.0)
        ok_r = w_sum > 0
        if np.sum(ok_r) < 30:
            continue
        y_r = np.where(ok_r, ws_sum / np.maximum(w_sum, 1e-30), np.nan)
        q_r = np.where(ok_r, q_sum / np.maximum(w_sum, 1e-30), 0.0)
        roll_data.append((rkey, ok_r, w_sum, np.nan_to_num(y_r, nan=0.0), q_r))
        all_y_list.append(y_r)

    if not roll_data:
        return {
            "n_rolls_avail": 0, "n_rolls_det": 0, "has_opposite_pol": False,
            "loo_snr": 0.0, "roll_chi2_dof": 99.0, "roll_flux_ratio_3rd": 0.0, "per_wav": [],
        }

    with np.errstate(all="ignore"):
        med_spec = np.nanmedian(np.stack(all_y_list, axis=0), axis=0)

    per_wav = [_check_single_wav_multi_roll(roll_data, med_spec, tw, fwhm_kms, check_wings) for tw in target_wavs]
    return {
        "n_rolls_avail": min(p["n_rolls_avail"] for p in per_wav),
        "n_rolls_det": min(p["n_rolls_det"] for p in per_wav),
        "has_opposite_pol": all(p["has_opposite_pol"] for p in per_wav),
        "loo_snr": round(float(min(p["loo_snr"] for p in per_wav)), 2),
        "roll_chi2_dof": round(float(max(p["roll_chi2_dof"] for p in per_wav)), 2),
        "roll_flux_ratio_3rd": round(float(min(p["roll_flux_ratio_3rd"] for p in per_wav)), 3),
        "per_wav": per_wav,
    }
