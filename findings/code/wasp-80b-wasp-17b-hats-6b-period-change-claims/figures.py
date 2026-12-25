#!/usr/bin/env python3
"""Draws the static figure and the two animations from the CSV files. Usage: figures.py [output_dir]. Needs matplotlib, pillow, numpy, astropy."""
import io, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
import contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import analyze as A
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
BG, INK, MUTE, GRID = "#0d1017", "#efefef", "#9c9c9c", "#262b35"
BLUE, ORANGE, AQUA = "#338ced", "#e76624", "#00a888"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 12, "text.color": INK, "axes.edgecolor": "#474747", "axes.labelcolor": MUTE,
                     "xtick.color": MUTE, "ytick.color": MUTE, "figure.facecolor": BG, "axes.facecolor": BG, "axes.spines.top": False, "axes.spines.right": False})
DAY = 86400.0
yr = lambda t: 2000 + (np.asarray(t) - 2451545) / 365.25


def curve(E, T, e, deg, floor=0.0):
    e = np.hypot(e, floor / DAY); m = np.mean(E); s = np.ptp(E); t0 = T[0]
    c = np.polyfit((E - m) / s, T - t0, deg, w=1 / e)
    return lambda x: t0 + np.polyval(c, (np.asarray(x, float) - m) / s)


arr = lambda L: tuple(np.array(v, float) for v in list(zip(*L))[:3])
# WASP-80 b
p80 = "WASP-80 b"
isu = lambda x: A.utc(x)
L80 = [x for x in A.lit[p80] if not A.sed(x)] + A.sp(p80)
E80, T80, e80 = arr(L80); U80 = np.array([isu(x) for x in L80]); G80 = np.array([len(x) == 4 and x[3] in ("TESS", "JWST") for x in L80])
fixed = T80 + U80 * A.out[p80]["utc_to_tdb_s"] / DAY
ref80 = curve(E80, fixed, e80, 1, A.FLOOR); claim_era = T80 < A.ERA; claim_era &= ~np.array([x[3] == "JWST" for x in L80])
def fit80(a):
    T = T80 + a * U80 * A.out[p80]["utc_to_tdb_s"] / DAY
    return T, curve(E80[claim_era], T[claim_era], e80[claim_era], 2)
# WASP-17 b
p17 = "WASP-17 b"; L17 = A.lit[p17] + A.sp(p17); E17, T17, e17 = arr(L17); B17 = np.array([A.ben(x) for x in L17]); era17 = np.array([x[3] != "JWST" and x[1] < A.ERA for x in L17])
f17 = T17 - B17 * A.out[p17]["light_travel_time_s"] / DAY; ref17 = curve(E17, f17, e17, 1, A.FLOOR)
# HATS-6 b
p6 = "HATS-6 b"; L6 = A.sp(p6); E6, T6, e6 = arr(L6); ref6 = curve(E6, T6, e6, 1, A.FLOOR); J6 = np.array([x[3] == "JWST" for x in L6])
wu = lambda n: A.t0 + A.P0 * n + 0.5 * A.P0 * A.dP * n * n


def dress(ax, yl):
    ax.grid(axis="y", color=GRID, lw=.8); ax.set_axisbelow(True); ax.axhline(0, color="#5a606c", lw=1); ax.set_ylim(*yl); ax.tick_params(length=0)
def pts(ax, t, y, e, c, z=5, ms=7, a=1.0):
    return ax.errorbar(t, y, e, fmt="o", ms=ms, color=c, mec=BG, mew=1.2, elinewidth=1.3, alpha=a, zorder=z)
G = "#8b93a3"


def static():
    fig, ax = plt.subplots(3, 1, figsize=(10.6, 12)); fig.subplots_adjust(left=.085, right=.97, top=.855, bottom=.035, hspace=.52)
    fig.text(.03, .972, "Three orbits that were reported to be changing", fontsize=21, weight="bold")
    fig.text(.03, .949, "Seconds each transit arrives early (−) or late (+) compared with a steady orbit", fontsize=12.5, color=MUTE)
    def head(a, t, s): a.text(0, 1.17, t, transform=a.transAxes, fontsize=14.5, weight="bold"); a.text(0, 1.055, s, transform=a.transAxes, fontsize=11.5, color=MUTE)
    a = ax[0]; dress(a, (-150, 95)); T, q = fit80(0); T1, q1 = fit80(1); n = np.linspace(E80.min(), E80[claim_era].max(), 200); t = yr(ref80(n)); d = lambda T, m: (T[m] - ref80(E80[m])) * DAY
    k = ~U80 & (e80 * DAY < 60); pts(a, yr(T80[k]), d(T80, k), e80[k] * DAY, G); pts(a, yr(T80[U80]), d(T80, U80), e80[U80] * DAY, ORANGE, 7); pts(a, yr(T80[U80]), d(fixed, U80), e80[U80] * DAY, BLUE, 8)
    a.plot(t, (q(n) - ref80(n)) * DAY, color=ORANGE, lw=2); a.plot(t, (q1(n) - ref80(n)) * DAY, color=BLUE, lw=2)
    a.text(2012.95, -84, "Discovery times left in UTC:\npublished orbit “shrinking”", color=INK, fontsize=11, va="center"); a.annotate("same times moved to TDB, +67 s", (yr(T80[U80])[1] + .06, 14), (2013.95, 74), fontsize=11, va="center", arrowprops=dict(arrowstyle="-", color=MUTE, lw=.8))
    head(a, "WASP-80 b: a clock label was wrong", "−30 ± 5 ms/yr becomes +7 ± 5 ms/yr once four listed times are converted from UTC to TDB")
    a = ax[1]; dress(a, (-260, 470)); a.set_xticks(range(2006, 2027, 4)); k = ~B17 & (e17 * DAY < 200); d = lambda T, m: (T[m] - ref17(E17[m])) * DAY
    pts(a, yr(T17[k]), d(T17, k), e17[k] * DAY, G); pts(a, yr(T17[B17]), d(T17, B17), e17[B17] * DAY, ORANGE, 7); pts(a, yr(T17[B17]), d(f17, B17), e17[B17] * DAY, BLUE, 8)
    n = np.linspace(E17.min(), E17[era17].max(), 200); t = yr(ref17(n))
    for T, c in ((T17, ORANGE), (f17, BLUE)): a.plot(t, (curve(E17[era17], T[era17], e17[era17], 2)(n) - ref17(n)) * DAY, color=c, lw=2)
    a.text(2008.75, 372, "One 2008 transit, listed 340 s late.\nThe light travel time that night was 314 s.", fontsize=11, va="center")
    head(a, "WASP-17 b: one transit drives the trend", "+99 ± 9 ms/yr becomes +7 ± 9 ms/yr if the light travel time was added twice (inferred, not confirmed)")
    a = ax[2]; dress(a, (-110, 330)); old = T6 < 2460400; pts(a, yr(T6[old]), ((T6 - ref6(E6)) * DAY)[old], (e6 * DAY)[old], G); pts(a, yr(T6[~old]), ((T6 - ref6(E6)) * DAY)[~old], (e6 * DAY)[~old], BLUE, 7)
    n = np.linspace(-20, E6.max() + 5, 300); y = (wu(n) - 0 - ref6(n + E6[J6][0] - round((T6[J6][0] - A.t0) / A.P0))) * DAY; a.plot(yr(wu(n)), y, color=ORANGE, lw=2)
    a.text(2024.55, 232, "Published ephemeris:\norbit “growing”", ha="right", fontsize=11, va="center"); a.text(2024.85, -78, "New TESS transits", fontsize=11, ha="center", va="center"); a.annotate("missed by\n257 ± 18 s", (2026.62, 130), ha="right", va="center", fontsize=12, weight="bold")
    head(a, "HATS-6 b: the forecast failed", "+230 ± 47 ms/yr published from data to 2024; transits up to October 2026 give −7 ± 25 ms/yr")
    for a in ax: a.set_ylabel("seconds")
    b = io.BytesIO(); fig.savefig(b, dpi=130); plt.close(fig); im = Image.open(b).convert("RGB")
    for q in (86, 80, 72, 60):
        im.save(f"{OUT}/figure.webp", quality=q, method=6)
        if os.path.getsize(f"{OUT}/figure.webp") < 145e3: break


def grab(fig):
    fig.canvas.draw(); return Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())
def write(name, F, D):
    for q in (72, 60, 48, 36, 25, 15):
        F[0].save(f"{OUT}/{name}", save_all=True, append_images=F[1:], duration=D, loop=0, quality=q, method=4, minimize_size=False)
        if os.path.getsize(f"{OUT}/{name}") < 146e3: break
    print(name, len(F), "frames, quality", q, os.path.getsize(f"{OUT}/{name}") // 1024, "KB")
ease = lambda u: u * u * (3 - 2 * u)


def star(ax, R, c1, c2):
    y, x = np.mgrid[-1:1:240j, -1:1:240j]; r = np.hypot(x, y); mu = np.sqrt(np.clip(1 - r * r, 0, 1)); im = np.zeros((240, 240, 4))
    im[..., :3] = np.array(c1) * mu[..., None] + np.array(c2) * (1 - mu[..., None]); im[..., 3] = np.clip((1 - r) * 60, 0, 1)
    ax.imshow(im, extent=(-R, R, -R, R), zorder=3, interpolation="bilinear")


def anim80():
    fig = plt.figure(figsize=(10, 5.6), dpi=80); s = fig.add_axes([.015, .1, .37, .7]); s.set_xlim(-1.2, 1.2); s.set_ylim(-1.2, 1.2); s.set_aspect("equal"); s.axis("off"); a = fig.add_axes([.47, .12, .51, .68]); dress(a, (-125, 85)); a.set_ylabel("seconds early (−) or late (+)")
    fig.text(.03, .915, "WASP-80 b is not spiralling in", fontsize=20, weight="bold"); sub = fig.text(.03, .855, "", fontsize=12.5, color=MUTE)
    fig.text(.2, .04, "orbit drawn schematically, change hugely exaggerated", fontsize=9, color=MUTE, ha="center")
    star(s, .3, (1, .62, .35), (.75, .2, .08)); tr, = s.plot([], [], lw=1.8, color=ORANGE); pl, = s.plot([], [], "o", ms=13, color="#c9d3e6", mec=BG)
    k = ~U80 & (e80 * DAY < 60); pts(a, yr(T80[k]), (T80[k] - ref80(E80[k])) * DAY, e80[k] * DAY, G); n = np.linspace(E80.min(), E80[claim_era].max(), 120); t = yr(ref80(n)); cv, = a.plot([], [], lw=2.6, color=ORANGE)
    x = yr(T80[U80]); mk, = a.plot([], [], "o", ms=10, mec=BG, mew=1.2, zorder=9); rt = a.text(.985, .93, "", transform=a.transAxes, ha="right", fontsize=17, weight="bold", va="center"); ck = a.text(2013.0, -88, "", fontsize=11.5, va="center")
    a.set_xlim(2011.9, 2024.9)
    al = [1.0] + [0.0] * 8 + [ease(i / 12) for i in range(1, 12)] + [1.0] * 10; F = []; D = [1800] + [130] * 29
    mix = lambda u: tuple((1 - u) * np.array(matplotlib.colors.to_rgb(ORANGE)) + u * np.array(matplotlib.colors.to_rgb(BLUE)))
    for i, u in enumerate(al):
        T, q = fit80(u); col = ORANGE if u < .5 else BLUE; cv.set_data(t, (q(n) - ref80(n)) * DAY); cv.set_color(col); mk.set_data(x, (T[U80] - ref80(E80[U80])) * DAY); mk.set_color(col)
        r = A.rate(E80[claim_era], T[claim_era], e80[claim_era]); rt.set_text("%+.0f ms per year".replace("-", "−") % r["rate"] if r["rate"] > 0 else "−%.0f ms per year" % -r["rate"])
        ck.set_text("4 discovery times, clock shift +%.0f s" % (u * A.out[p80]["utc_to_tdb_s"]))
        sub.set_text("As published: early times in UTC, the rest in TDB" if u == 0 else "Putting the early times on the same clock (UTC to TDB)" if u < 1 else "All times on one clock: consistent with a constant orbit")
        ph = 2 * np.pi * i / 10; th = np.linspace(ph - 2 * np.pi * 2.6, ph, 260); rad = .82 + (1 - u) * .13 * (ph - th - 2 * np.pi * 1.1) / (2 * np.pi); tr.set_data(rad * np.cos(th), rad * np.sin(th)); tr.set_color(col); pl.set_data([rad[-1] * np.cos(ph)], [rad[-1] * np.sin(ph)])
        F.append(grab(fig))
    write("wasp80_clock.webp", F, D); plt.close(fig); return F


def anim6():
    fig = plt.figure(figsize=(10, 5.6), dpi=96); a = fig.add_axes([.085, .08, .895, .72]); dress(a, (-125, 330)); a.set_xlim(2018.7, 2027.05); a.set_ylabel("seconds early (−) or late (+)")
    fig.text(.03, .925, "HATS-6 b: a growing orbit makes a forecast, and the sky disagrees", fontsize=17.5, weight="bold"); sub = fig.text(.03, .865, "", fontsize=12.5, color=MUTE)
    off = E6[J6][0] - round((T6[J6][0] - A.t0) / A.P0); n = np.linspace(-20, E6.max() + 5, 400); X = yr(wu(n)); Y = (wu(n) - ref6(n + off)) * DAY; y = (T6 - ref6(E6)) * DAY; x = yr(T6)
    cv, = a.plot([], [], lw=2.6, color=ORANGE); hd, = a.plot([], [], "o", ms=9, color=ORANGE, mec=BG); lab = a.text(0, 0, "published ephemeris", fontsize=11.5, ha="right", va="center"); gap = a.text(2026.9, 105, "", fontsize=15, weight="bold", ha="right")
    B = [pts(a, x[i:i + 1], y[i:i + 1], e6[i:i + 1] * DAY, G if T6[i] < 2460400 else BLUE, 7, 9) for i in range(len(x))]
    a.text(2021.0, -108, "data behind the claim, to January 2024", fontsize=11, ha="center", color=MUTE); a.text(2025.9, -108, "new TESS transits", fontsize=11, ha="center", color=MUTE); a.axvline(2024.4, color="#474747", lw=1, ymax=.93)
    now = [2026.95] + list(np.linspace(2018.95, 2024.2, 14)) + list(np.linspace(2024.4, 2026.95, 22)) + [2026.95] * 5; F = []
    for t in now:
        m = X <= t; cv.set_data(X[m], Y[m]); hd.set_data([X[m][-1]], [Y[m][-1]]); lab.set_position((X[m][-1] - .15, Y[m][-1] + 12))
        for b, xi in zip(B, x):
            for o in b.get_children(): o.set_visible(bool(xi <= t))
        sub.set_text("Seconds each transit arrives early or late compared with a steady orbit  ·  %d" % int(t)); gap.set_text("missed by\n257 ± 18 s" if t >= 2026.9 else ""); F.append(grab(fig))
    write("hats6_forecast.webp", F, [1800] + [110] * 14 + [120] * 22 + [500] * 5); plt.close(fig); return F


if __name__ == "__main__":
    static(); a = anim80(); b = anim6()
