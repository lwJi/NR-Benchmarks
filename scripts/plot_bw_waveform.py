#!/usr/bin/env python3
"""Plot BW Multipole .asc files and write PNGs.

Each file is one mode of Psi4. The name is
``mp_psi4_l<ell>_m<m>_r<radius>.asc``. Three whitespace-separated columns
give simulation time t, and the real and imaginary parts, with no header
and no radius scaling. BW has no mass scale, so the axes are t and Psi4.
Requires matplotlib.

    scripts/plot_bw_waveform.py BW/LeanBSSNMoL/bw-LeanBSSNMoL-N1-rk423-psi4/mp_psi4_l2_m0_r30.00.asc
    scripts/plot_bw_waveform.py BW/LeanBSSNMoL/bw-LeanBSSNMoL-N1-rk423-psi4 --ell 2 --em 0 -o /tmp/bw-l2m0
"""

import argparse
import math
import re
from pathlib import Path


MODE_NAME = re.compile(
    r"l(?P<ell>\d+)_m(?P<em>-?\d+)_r(?P<radius>[0-9]+(?:\.[0-9]+)?)"
)


def load_asc(path):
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


def mode_from_name(path):
    """Read ell, m, and radius from a Multipole filename, if present."""
    match = MODE_NAME.search(path.name)
    if match is None:
        return None
    return {
        "ell": int(match.group("ell")),
        "em": int(match.group("em")),
        "radius": float(match.group("radius")),
    }


def collect_files(paths, ell, em):
    """Expand files and directories into Multipole .asc paths."""
    found = []
    for path in paths:
        if path.is_dir():
            found.extend(sorted(path.glob("*.asc")))
        elif path.is_file():
            found.append(path)
        else:
            raise SystemExit(f"{path}: file not found")
    selected = []
    for path in found:
        mode = mode_from_name(path)
        if ell is not None and (mode is None or mode["ell"] != ell):
            continue
        if em is not None and (mode is None or mode["em"] != em):
            continue
        selected.append(path)
    if not selected:
        raise SystemExit("no .asc files matched")
    return selected


def plot_mode(time, real, imag, dest, title, mode):
    """Write a two-panel figure of one mode and its amplitude."""
    import matplotlib.pyplot as plt

    amplitude = [math.hypot(re, im) for re, im in zip(real, imag)]
    use_log = min(amplitude) > 0
    peak = max(range(len(amplitude)), key=amplitude.__getitem__)
    if mode is None:
        ylabel = r"$\Psi_{4}$"
        amplitude_label = r"$|\Psi_{4}|$"
        subtitle = "Real and imaginary parts, without radius scaling"
    else:
        ylabel = rf"$\Psi_{{4}}^{{{mode['ell']},{mode['em']}}}$"
        amplitude_label = rf"$|\Psi_{{4}}^{{{mode['ell']},{mode['em']}}}|$"
        subtitle = (
            rf"Extraction radius $r = {mode['radius']:g}$. "
            "Real and imaginary parts, without radius scaling"
        )

    fig, axes = plt.subplots(
        2, 1, figsize=(9.2, 5.6), sharex=True, constrained_layout=True
    )
    fig.suptitle(title, fontsize=16, color="#1b3a4b", x=0.0, ha="left")
    axes[0].set_title(subtitle, loc="left", fontsize=10, color="#35566b")
    axes[0].plot(time, real, color="#1f77b4", lw=1.4, label="Real")
    axes[0].plot(time, imag, color="#ff7f0e", lw=1.4, label="Imaginary")
    axes[0].set_ylabel(ylabel)
    axes[0].ticklabel_format(axis="y", style="sci", scilimits=(-2, 3))
    low, high = axes[0].get_ylim()
    axes[0].set_ylim(low, high + 0.22 * (high - low))
    axes[0].legend(frameon=False, loc="upper left", ncol=2)

    axes[1].plot(time, amplitude, color="#0d7a6f", lw=1.4)
    axes[1].plot(time[peak], amplitude[peak], "o", color="#0d7a6f", ms=5)
    axes[1].annotate(
        f"Peak at t = {time[peak]:.2f}",
        (time[peak], amplitude[peak]),
        xytext=(-8, 10),
        textcoords="offset points",
        ha="right",
        color="#1b3a4b",
    )
    axes[1].set_ylabel(amplitude_label)
    axes[1].set_xlabel(r"Simulation time $t$")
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


def destination(path, output, several):
    """Choose the PNG path for one input."""
    if output is None:
        return path.with_suffix(".png")
    if output.is_dir() or several:
        return output / (path.stem + ".png")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "paths",
        nargs="+",
        type=Path,
        help="Multipole .asc files, or a directory of them",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="PNG file, or a directory when plotting more than one mode",
    )
    parser.add_argument("--title", help="figure title (one input file only)")
    parser.add_argument("--ell", type=int, help="keep only this ell")
    parser.add_argument("--em", type=int, help="keep only this m")
    args = parser.parse_args()

    files = collect_files(args.paths, args.ell, args.em)
    several = len(files) > 1
    if several and args.title:
        raise SystemExit("--title applies to a single file")
    if several and args.output is not None:
        args.output.mkdir(parents=True, exist_ok=True)

    for path in files:
        time, real, imag = load_asc(path)
        mode = mode_from_name(path)
        if mode is None:
            title = args.title or path.stem
        else:
            title = args.title or (
                rf"$\Psi_{{4}}^{{{mode['ell']},{mode['em']}}}$ at $r = {mode['radius']:g}$"
            )
        dest = destination(path, args.output, several)
        plot_mode(time, real, imag, dest, title, mode)
        print(dest)


if __name__ == "__main__":
    main()
