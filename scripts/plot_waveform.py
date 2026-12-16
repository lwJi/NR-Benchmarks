#!/usr/bin/env python3
"""Plot a waveform time series and write a PNG.

The input is the Q1 waveform file: three whitespace-separated columns and
no header. The columns are simulation time t/M, the real part, and the
imaginary part. Requires matplotlib.

    scripts/plot_waveform.py Q1/Z4cowGPU/q1-Z4cowGPU-N4-600M-psi4-22-r60.tsv
"""

import argparse
import math
from pathlib import Path


def load_waveform(path):
    """Return time, real, and imaginary samples."""
    time, real, imag = [], [], []
    for lineno, raw in enumerate(path.read_text().splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) < 3:
            raise SystemExit(f"{path}:{lineno}: expected three columns, got {len(parts)}")
        try:
            sample = (float(parts[0]), float(parts[1]), float(parts[2]))
        except ValueError:
            if not time:
                continue
            raise SystemExit(f"{path}:{lineno}: non-numeric sample") from None
        time.append(sample[0])
        real.append(sample[1])
        imag.append(sample[2])
    if len(time) < 2:
        raise SystemExit(f"{path}: need at least two samples")
    return time, real, imag


def plot_waveform(time, real, imag, dest, title, radius):
    """Write a two-panel figure of the mode and its amplitude."""
    import matplotlib.pyplot as plt

    amplitude = [math.hypot(re, im) for re, im in zip(real, imag)]
    use_log = min(amplitude) > 0
    peak = max(range(len(amplitude)), key=amplitude.__getitem__)

    fig, axes = plt.subplots(
        2, 1, figsize=(9.2, 5.6), sharex=True, constrained_layout=True
    )
    fig.suptitle(title, fontsize=16, color="#1b3a4b", x=0.0, ha="left")
    subtitle = "Real and imaginary parts, without radius scaling"
    if radius is not None:
        subtitle = (
            rf"Extraction radius $r = {radius:g}\,M$. "
            "Real and imaginary parts, without radius scaling"
        )
    axes[0].set_title(subtitle, loc="left", fontsize=10, color="#35566b")
    axes[0].plot(time, real, color="#1f77b4", lw=1.4, label="Real")
    axes[0].plot(time, imag, color="#ff7f0e", lw=1.4, label="Imaginary")
    axes[0].set_ylabel(r"$M^{2}\Psi_{4}^{22}$")
    axes[0].ticklabel_format(axis="y", style="sci", scilimits=(-2, 3))
    low, high = axes[0].get_ylim()
    axes[0].set_ylim(low, high + 0.22 * (high - low))
    axes[0].legend(frameon=False, loc="upper left", ncol=2)

    axes[1].plot(time, amplitude, color="#0d7a6f", lw=1.4)
    axes[1].plot(time[peak], amplitude[peak], "o", color="#0d7a6f", ms=5)
    axes[1].annotate(
        f"Peak at t/M = {time[peak]:.2f}",
        (time[peak], amplitude[peak]),
        xytext=(-8, 10),
        textcoords="offset points",
        ha="right",
        color="#1b3a4b",
    )
    axes[1].set_ylabel(r"$M^{2}|\Psi_{4}^{22}|$")
    axes[1].set_xlabel(r"Simulation time $t/M$")
    if use_log:
        axes[1].set_yscale("log")

    for axis in axes:
        axis.set_xlim(time[0], time[-1])
        axis.grid(True, alpha=0.35)
        axis.spines["top"].set_visible(False)
        axis.spines["right"].set_visible(False)

    dest.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest, dpi=140)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("waveform", type=Path, help="three-column waveform TSV")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="PNG path (default: the TSV name with a .png suffix)",
    )
    parser.add_argument("--title", help="figure title (default: the TSV stem)")
    parser.add_argument(
        "--radius",
        type=float,
        help="extraction radius in M, written into the subtitle",
    )
    args = parser.parse_args()
    if not args.waveform.is_file():
        raise SystemExit(f"{args.waveform}: file not found")

    time, real, imag = load_waveform(args.waveform)
    dest = args.output or args.waveform.with_suffix(".png")
    title = args.title or args.waveform.stem
    plot_waveform(time, real, imag, dest, title, args.radius)
    print(dest)


if __name__ == "__main__":
    main()
