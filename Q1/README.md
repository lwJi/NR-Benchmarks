# Q1 binary black hole

| Code | Version (optional) | Machine | Nodes | Finest Δx/M (optional) | Speed (M/h) | Parfile |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Z4cowGPU | [SpacetimeX@6deff88f](https://github.com/EinsteinToolkit/SpacetimeX/commit/6deff88f6fdbf6a5afed06d914fd8e56a279a321)<br>[CarpetX@48ed5ca3](https://github.com/EinsteinToolkit/CarpetX/commit/48ed5ca3127efc56fbcb793b68127dd7e26028fe) | TACC Vista | 4 | 5/384 | 135.66 | [q1-Z4cowGPU-N4.par](Z4cowGPU/q1-Z4cowGPU-N4.par) |

Speed is the simulated time advanced in units of M per wall-clock hour of
evolution, excluding initialization. Report the speed of the whole run across
all nodes.

The Vista run started from an iteration-zero checkpoint and advanced
26.6667 M in 707.633 seconds (CarpetX total evolution time).

Grid layouts, numerical methods and output settings can differ. Check the
linked parfiles when comparing speeds.

## Add a run

Open a pull request with two changes.

1. Add the parameter file you ran under `Q1/<code>/`. Create the directory
   if needed and choose a filename that preserves existing runs.
2. Add a row to the table above. Use `—` for either optional field you skip.

```markdown
| <code> | <version or —> | <machine> | <nodes> | <Δx/M or —> | <speed> | [<file>](<code>/<file>) |
```

For **Version**, use the short Git hash or release tag used to build the
executable. Link to the upstream commit when possible. If you include
multiple revisions, label each one, e.g. `SpacetimeX@<hash>, CarpetX@<hash>`.

## Shared initial data

Use the equal-mass, nonspinning binary in the [Q1 reference parfile](Z4cowGPU/q1-Z4cowGPU-N4.par).
In simulation units, each puncture has bare mass 0.4824. The punctures at
x = ±4 have momenta pᵧ = ±0.114, respectively. All other position and
momentum components are zero.

To match the Vista run, use a finest grid spacing of **5 M / 384** (about
0.01302 M). Other resolutions are welcome. Choose the gauge, refinement
hierarchy and evolution settings that work best for your code.
