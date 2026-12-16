# Q1 binary black hole

| Code | Version (optional) | Machine | Nodes | Finest Δx/M (optional) | Speed (M/h) | Parfile | Diagnostics (optional) |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| Z4cowGPU | [lwJi/SpacetimeX@6deff88f](https://github.com/lwJi/SpacetimeX/commit/6deff88f6fdbf6a5afed06d914fd8e56a279a321)<br>[lwJi/CarpetX@48ed5ca3](https://github.com/lwJi/CarpetX/commit/48ed5ca3127efc56fbcb793b68127dd7e26028fe) | TACC Vista | 4 | 5/384 | 137.21 | [q1-Z4cowGPU-N4-600M.par](Z4cowGPU/q1-Z4cowGPU-N4-600M.par) | [waveform](Z4cowGPU/q1-Z4cowGPU-N4-600M-psi4-22-r60.png) · [raw data](Z4cowGPU/q1-Z4cowGPU-N4-600M-psi4-22-r60.tsv) |

Speed is the simulated time advanced in units of M per wall-clock hour of
evolution, excluding initialization. Report the speed of the whole run across
all nodes.

The Vista run started from an iteration-zero checkpoint and advanced
600 M in 15,741.8 seconds (CarpetX total evolution time).
The [thornlist](Z4cowGPU/q1-Z4cowGPU-N4-600M.th) used to build the Vista
executable points to the upstream SpacetimeX and CarpetX repositories.
For this run, use the fork commits linked in **Version**.

The waveform file contains 2,880 samples of the (ℓ, m) = (2, 2) mode of Ψ₄
at r = 60 M. Its three whitespace-separated columns give simulation time
t/M and the real and imaginary parts of M²Ψ₄²², without radius scaling.

Grid layouts, numerical methods and output settings can differ. Check the
linked parfiles when comparing speeds.

## Add a run

Open a pull request with two changes.

1. Add the parameter file you ran under `Q1/<code>/`. Create the directory
   if needed and choose a filename that preserves existing runs.
2. Add a row to the table above. Use `—` for each optional field you skip.

```markdown
| <code> | <version or —> | <machine> | <nodes> | <Δx/M or —> | <speed> | [<file>](<code>/<file>) | <diagnostic links or —> |
```

For **Version**, use the short Git hash or release tag used to build the
executable. When possible, link to the commit in the repository or fork
you built from. If you include multiple revisions, label each one,
e.g. `SpacetimeX@<hash>, CarpetX@<hash>`.

### Optional diagnostics

You can share a waveform, puncture tracks, both, or neither. Link to a plot
or public data from the measured run in **Diagnostics** using
`[waveform](URL) · [tracks](URL)`. Omit any link you don't have.
You can include the waveform time series alongside its plot. Keep logs,
checkpoints and other raw simulation output outside this repository.

- **Waveform** — Prefer the (ℓ, m) = (2, 2) mode of Ψ₄. Include the
  extraction radius, time convention and normalization with the data.
- **Puncture tracks** — Include both punctures' coordinates as a function
  of simulation time. Tracks depend on the gauge, which can vary across runs.

## Shared initial data

Use the equal-mass, nonspinning binary in the [Q1 reference parfile](Z4cowGPU/q1-Z4cowGPU-N4-600M.par).
In simulation units, each puncture has bare mass 0.4824. The punctures at
x = ±4 have momenta pᵧ = ±0.114, respectively. All other position and
momentum components are zero.

To match the Vista run, use a finest grid spacing of **5 M / 384** (about
0.01302 M). Other resolutions are welcome. Choose the gauge, refinement
hierarchy and evolution settings that work best for your code.
