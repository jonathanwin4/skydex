"""Plot the three measured CFHT frames on a common sky grid, with fixed K predictions.

Pass a directory containing the three unmodified CADC cutouts in frames.csv
under their product names, e.g. 691381p.fits. No network or orbit fit is used.
"""
import argparse
import csv
import hashlib
from datetime import datetime, timedelta, timezone
from pathlib import Path
import warnings

from astropy.io import fits
from astropy.wcs import FITSFixedWarning, WCS
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.lines import Line2D
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates

HERE = Path(__file__).resolve().parent
RA, DEC = 133.66950, 18.89684
COS = np.cos(np.radians(DEC))
DX, DY = 7.8, 5.2
IDS = ("691381p", "691385p", "691391p")
INK, MUTED, TEAL, GOLD = "#102e37", "#44616d", "#006c64", "#ffce65"


def rows(name):
    with (HERE / name).open(newline="") as handle:
        return {r["id"]: r for r in csv.DictReader(handle) if r["id"] in IDS}


def project(wcs, plate, sky):
    # Gaia field-star correction to the cutout header WCS, zero-based pixels.
    xy = wcs.all_world2pix(sky, 0)
    mat = np.array([float(plate[k]) for k in ("offset_x", "offset_y", "dx_dx",
                                               "dy_dx", "dx_dy", "dy_dy")]).reshape(3, 2)
    return xy + mat[0] + xy @ mat[1:]


def field(file, meta, plate, obs):
    content = file.read_bytes()
    if hashlib.sha256(content).hexdigest() != meta["sha256"]:
        # CADC can regenerate the Java FITS timestamp in the SIMPLE comment.
        if not content[:44].endswith(b"Java FITS: ") or \
                hashlib.sha256(content[:44] + content[72:]).hexdigest() != plate["stable_sha256"]:
            raise ValueError(f"Check the original cutout for {file.name}")
    data, header = fits.getdata(file, header=True)
    start = datetime(1858, 11, 17, tzinfo=timezone.utc) + timedelta(days=header["MJD-OBS"])
    middle = start + timedelta(seconds=header["EXPTIME"] / 2)
    epoch = datetime.fromisoformat(obs["utc"].replace("Z", "+00:00"))
    if abs((middle - epoch).total_seconds()) > 0.002:
        raise ValueError("Check the exposure midpoint")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FITSFixedWarning)
        wcs = WCS(header).celestial
    ra, dec = float(obs["RA_deg"]), float(obs["Dec_deg"])
    measured = project(wcs, plate, np.array([[ra, dec]]))[0]
    recorded = [float(plate["centroid_x"]), float(plate["centroid_y"])]
    if np.linalg.norm(measured - recorded) > 0.001:
        raise ValueError("Centroid and plate disagree")
    # One fixed celestial grid for all exposures, north up and east left.
    north, west = np.indices((240, 360), dtype=float)
    north = DY * ((north + 0.5) / 120 - 1)
    west = DX * ((west + 0.5) / 180 - 1)
    world = np.column_stack((RA - west.ravel() / (3600 * COS), DEC + north.ravel() / 3600))
    xy = project(wcs, plate, world)
    x0, y0 = np.floor(xy.min(axis=0)).astype(int) - 13
    x1, y1 = np.ceil(xy.max(axis=0)).astype(int) + 14
    pixels = data[y0:y1, x0:x1].astype(float)
    if not np.isfinite(pixels).all():
        raise ValueError("Unexpected missing pixels")
    smooth = gaussian_filter(pixels, sigma=1.7)
    background = np.median(smooth)
    scatter = 1.4826 * np.median(np.abs(smooth - background))
    sample = map_coordinates((smooth - background) / scatter, (xy - [x0, y0]).T[::-1],
                             order=1, mode="constant", cval=np.nan)
    return sample.reshape(west.shape)


def main(folder, out):
    frames, obs, plate, oc = map(rows, ("frames.csv", "additions.csv", "cfht-plates.csv",
                                         "case-k.csv"))
    fig = plt.figure(figsize=(12, 5.5), facecolor="#fafbf9")
    def label(x, y, text, size=12, color=MUTED, **kw):
        fig.text(x, y, text, fontsize=size, color=color, **kw)

    label(.036, .886, "as09c2b   /   24 February 2003", 22, INK, weight="bold")
    label(.965, .896, "CFHT  /  MegaCam    •    r band", 13, TEAL, ha="right", weight="bold")
    label(.036, .804, "One fixed field across 34.9 minutes. Gold arcs mark the position predicted by James Mifflin’s orbit.", 12.8)
    for j, key in enumerate(IDS):
        o, k = obs[key], oc[key]
        stamp = field(folder / (key + ".fits"), frames[key], plate[key], o)
        left = .036 + .314 * j
        mid = datetime.fromisoformat(o["utc"].replace("Z", "+00:00"))
        clock = (mid + timedelta(seconds=0.5)).strftime("%H:%M:%S UTC")
        label(left, .707, clock, 13.5, INK, weight="bold")
        label(left + .300, .707, key, 12, MUTED, ha="right")
        ax = fig.add_axes([left, .239, .300, .300 * 12 / 5.5 * DY / DX])
        ax.imshow(stamp, origin="lower", extent=(-DX, DX, -DY, DY),
                  cmap="gray", vmin=-1.6, vmax=5.3, interpolation="nearest")
        ax.set_axis_off()
        x = (RA - float(o["RA_deg"])) * COS * 3600 + float(k["east_as"])
        y = (float(o["Dec_deg"]) - DEC) * 3600 - float(k["north_as"])
        for ang in range(20, 360, 90):
            ax.add_patch(Arc((x, y), 2.8, 2.8, theta1=ang, theta2=ang+50,
                             linewidth=1.6, color=GOLD))
        if j == 0:
            ax.plot([-6.85, -4.85], [-4.28, -4.28], color="white", lw=2)
            ax.text(-4.50, -4.28, "2″", va="center", color="white", fontsize=10, weight="bold")
        label(left, .180, f"PSF S/N  {float(o['signal_score']):.1f}", 11.5, INK, weight="bold")
        label(left + .300, .180, f"Offset  {float(k['radial_as']):.2f}″", 11.5, ha="right")
    fig.add_artist(Line2D([.036, .964], [.139, .139], color="#c8d8d8"))
    label(.036, .081, "North up, east left   •   15.6″ × 10.4″ per frame   •   Gaussian smoothing (σ = 1.7 pixels) and the same noise scale", 10.7)
    label(.036, .033, "CFHT programme 03AH55   /   MegaTeam   /   CADC", 10)
    label(.965, .033, "A. Sibilev    •    Case K", 10, ha="right")
    fig.savefig(out, dpi=125, pil_kwargs={"lossless": True, "method": 6})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cutouts", type=Path)
    parser.add_argument("--out", type=Path, default=Path("cfht.webp"))
    args = parser.parse_args()
    main(args.cutouts, args.out)
