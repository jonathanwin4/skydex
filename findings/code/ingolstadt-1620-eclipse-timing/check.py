# SPDX-License-Identifier: MIT
"""Compare the Ingolstadt times offline with Python 3.10+.

See Wicoff, 18 Dec 2026, doi:10.5194/egusphere-2026-5910-CC1, December
paragraphs 1 and 2. The source values below are entered by hand. This tests
arithmetic on comparable evening times, not the translation or the clocks.
Add --figure to write timing.png in the working directory (Matplotlib 3.10.8).
"""
from argparse import ArgumentParser


def clock(minutes):
    h, m = divmod(minutes, 60)
    return f"{h:02d}:{m:02d}"


def draw(entry, record, duration):
    import matplotlib as mpl
    mpl.use("Agg")
    import matplotlib.pyplot as plt
    mpl.rcdefaults()
    navy, teal, rust, grey = "#132f46", "#00645f", "#983e18", "#4a6071"
    fig = plt.figure(figsize=(8, 4.35), dpi=160, facecolor="white")
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(-5, duration + 5), ylim=(0, 1))
    ax.axis("off")
    elapsed = record - entry
    gap = duration - elapsed

    def label(x, y, value, size, color=navy, ha="left", bold=False):
        ax.text(x, y, value, ha=ha, va="center", color=color, fontsize=size,
                weight="bold" if bold else "normal")

    label(-2, .91, "Ingolstadt  ·  9 December 1620", 21, bold=True)
    label(-2, .80, "Assuming comparable local times", 16, grey)
    # The first two symbols represent reported events. Only the last
    # is an extrapolation. No interval is plotted as time without light.
    for x, time, name, align, color, symbol in [
        (0, "~" + clock(entry), "Totality begins", "left", navy, "o"),
        (elapsed, clock(record), "Glow recorded", "center", teal, "o"),
        (duration, "~" + clock(entry + duration), f"If {duration} min from entry", "right", rust, "D"),
    ]:
        col = x + {"left": -2, "center": -0.6, "right": 2.4}[align]
        label(col, .61, time, 21, color, align, True)
        label(col, .49, name, 14, color, align)
        ax.plot(x, .395, symbol, color=color, ms=10, zorder=3,
                markerfacecolor="white" if symbol == "D" else color, markeredgewidth=2)
    ax.plot([0, elapsed], [.395, .395], color="#95a9b1", lw=1.6)
    ax.plot([elapsed, duration], [.395, .395], color=rust, lw=1.6, ls=(0, (4, 3)))
    label(elapsed/2, .312, f"~{elapsed} min", 16, navy, "center", True)
    label(elapsed+gap/2, .312, f"~{gap} min", 16, rust, "center", True)
    ax.axhline(.21, .05, .95, lw=.8, color="#bac8cd")
    label(-2, .11, "How long any one observer lost sight of the Moon is unknown.", 14, grey)
    fig.savefig("timing.png", metadata={"Software": None})
    plt.close(fig)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    # Historia coelestis (1666), right column p. 935 to left column p. 936.
    entry = 17 * 60 + 33   # H. 5. 33' (estimated, possibly earlier)
    record = 18 * 60       # H. 6, angular separations to a glow
    totality = 60 + 32     # H. 1. 32', interval in full shadow
    estimate = 45          # approximate gloss in atlas TLE_1600_1800 I100
    elapsed = record - entry
    end = entry + estimate  # hypothetical common start, not a reported time
    gap = end - record
    if (elapsed, clock(end), gap, totality) != (27, "18:18", 18, 92):
        raise ValueError("Check the source inputs and clock arithmetic")
    print(f"Entry ~{clock(entry)} to glow record {clock(record)}: ~{elapsed} min if comparable")
    print(f"If ~{estimate} min from entry: end ~{clock(end)}, ~{gap} min after the record")
    print(f"Whole of totality as reported: {totality} min")
    if args.figure:
        draw(entry, record, estimate)
