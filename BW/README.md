# BW Brill wave

| Code | Version | Machine | Nodes | Time integrator | Finest Δx | Speed (t/h) | Parfile | Provenance | Waveform |
| --- | --- | --- | ---: | --- | ---: | ---: | --- | --- | --- |
| LeanBSSNMoL (Carpet) | [cactusnumerical@c4216ce3](https://bitbucket.org/cactuscode/cactusnumerical/commits/c4216ce3d9ab5826b7466748e528b787dbaa66ce)<br>[Carpet@20803d26](https://github.com/einsteintoolkit/Carpet/commit/20803d26b29ed9e2139dcc07cd39398250fe5fdb)<br>all thorns: see provenance | Rostam medusa | 1 | RK4-2(3) | 1/4 | 138.95 | [bw-LeanBSSNMoL-N1-rk423.par](LeanBSSNMoL/bw-LeanBSSNMoL-N1-rk423.par) | [provenance](LeanBSSNMoL/bw-LeanBSSNMoL-N1-rk423-provenance.md) · [thornlist](LeanBSSNMoL/bw-LeanBSSNMoL-N1-rk423.th) · [option list](LeanBSSNMoL/bw-LeanBSSNMoL-N1-rk423.cfg) | [Ψ₄ multipoles](LeanBSSNMoL/bw-LeanBSSNMoL-N1-rk423-psi4/) |

Speed is the simulated time advanced per wall-clock hour of evolution,
excluding initialization, for the whole run across all nodes. Unlike
[Q1](../Q1/README.md), BW has no mass scale. Time and length are in the
simulation's units, so speeds compare only between BW runs.

The LeanBSSNMoL run advanced from t = 0 to t = 40.05 in 1037.66 s of evolution
on one node (8 MPI ranks × 1 thread). The provenance file records the
repositories, branches and commit hashes of every thorn the run used, plus
the machine, operating system, compilers and timing calculation.

## Setup

BW is a vacuum Brill wave, a pure gravitational-wave initial data set with no
black hole. It tests an evolution code's handling of a strong, nonlinear wave
pulse on a mesh-refined grid without the cost of a binary.

- **Initial data.** Time-symmetric Brill data (`IDBrillData`) with Gundlach's
  form of the seed function, `q_function = "gundlach"`: amplitude a = 0.1,
  b = 2, c = 2, widths σ_ρ = σ_r = 2, centred at r₀ = 0, no 3D deformation
  (`brill3d_d = 0`). The data are axisymmetric about the z axis. The
  Hamiltonian constraint is solved for the conformal factor by successive
  over-relaxation to a tolerance of 10⁻⁶ with a Robin outer boundary.
- **Gauge.** Initial lapse one, shift zero. The parfile gives the evolution
  gauge.
- **Domain.** The cube [−48, 48]³ with coarse spacing 1.0 and three levels.
  The refined levels are boxes of half-width 34 (spacing 1/2) and 4
  (spacing 1/4) centred on the origin.
- **Duration and output.** Evolve to t = 40. Decompose Ψ₄ into spin-weight −2
  spherical harmonics up to ℓ = 4 on spheres of radius 14, 20 and 30.

## Waveform data

Each file `mp_psi4_l<ℓ>_m<m>_r<r>.asc` holds one mode Ψ₄^{ℓm} at extraction
radius r, written by `Multipole`. Its three whitespace-separated columns
give simulation time t, and the real and imaginary parts of Ψ₄^{ℓm}, without
radius scaling and without a header. Plot one mode, or every mode in the
directory, with
[`scripts/plot_bw_waveform.py`](../scripts/plot_bw_waveform.py). The run samples every 0.225 in time,
179 samples to t = 40.05. Spheres use 40 × 80 points in θ × φ with midpoint
integration. The data are axisymmetric, so (ℓ, m) = (2, 0) carries the wave,
peaking at |Ψ₄| = 6.3 × 10⁻³ at r = 30. The Cartesian grid has four-fold
symmetry about z, and it excites the m = ±4 modes. At ℓ = 4 they reach about
2 × 10⁻⁴, a few percent of the (2, 0) peak. Modes with |m| = 1, 2 and 3
stay below 10⁻⁶.

## Add a run

1. Add the parameter file you ran under `BW/<code>/`, and keep existing files.
2. Add a row to the table above, with the time integrator you used.
3. If you can, include the provenance the LeanBSSNMoL entry has: a thornlist
   or build manifest, the branches and commit hashes, the machine, the
   operating system and compiler versions, and the build options.

Keep logs, checkpoints and other raw simulation output out of the repository.
