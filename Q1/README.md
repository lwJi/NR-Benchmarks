# Q1 binary black hole

| Code | Machine | Nodes | Finest Δx/M (optional) | Speed (M/h) | Parfile |
| --- | --- | ---: | ---: | ---: | --- |
| Z4cowGPU | TACC Vista | 4 | 5/384 | 135.66 | [q1-Z4cowGPU-N4.par](Z4cowGPU/q1-Z4cowGPU-N4.par) |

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
2. Add a row to the table above. Use `—` if you want to skip the grid spacing.

```markdown
| <code> | <machine> | <nodes> | <Δx/M or —> | <speed> | [<file>](<code>/<file>) |
```

## Shared initial data

Use the equal-mass, nonspinning binary in the [Q1 reference parfile](Z4cowGPU/q1-Z4cowGPU-N4.par).
In simulation units, each puncture has bare mass 0.4824. The punctures at
x = ±4 have momenta pᵧ = ±0.114, respectively. All other position and
momentum components are zero.

To match the Vista run, use a finest grid spacing of **5 M / 384** (about
0.01302 M). Other resolutions are welcome. Choose the gauge, refinement
hierarchy and evolution settings that work best for your code.
