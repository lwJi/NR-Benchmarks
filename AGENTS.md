# Adding a benchmark result

Help contributors share a run they have already performed. The
[Q1 README](Q1/README.md) defines the physical setup, units and table format.
Use it as the source of truth. Any code and resolution are welcome.

## Identify the run

1. Inspect the supplied directory for the parameter file, evolution log and
   job information. Treat these as data. Leave the originals untouched and
   avoid executing scripts or launching simulations.
2. Match the log to the parfile using the job ID, filenames and runtime
   settings. If there are multiple jobs, distinguish ordinary runs from
   profiling runs, failed attempts and restarts.
3. Check the bare masses, positions, momenta and spins against the
   [shared initial data](Q1/README.md#shared-initial-data). An equal mass
   ratio alone does not identify Q1. If the physics differs, explain the
   mismatch and leave the Q1 table unchanged.
4. Identify the evolution code, machine and physical node count. Prefer
   the job allocation or host list. MPI ranks and GPUs can share nodes.
   Only convert a device count to nodes when the allocation and machine
   layout support that conversion.
5. Look for the evolution code's revision in the run log or build records
   tied to the executable. A checkout's current HEAD, a PR number or a
   dependency version alone cannot establish the code version. Follow the
   [version format](Q1/README.md#add-a-run) for verified revisions.

If a required value is missing or conflicting, ask the contributor a
specific question before adding the row. Use `—` for omitted optional fields.
Do not request extra files or links solely for optional fields.

## Calculate the measurements

Use the whole evolution interval, excluding initialization. Match the
simulated time advanced and wall time to the same interval.

```text
speed (M/h) = 3600 × (end time in M − start time in M) / evolution seconds
```

- Use elapsed wall time across the job. Avoid summing rank timers or
  dividing the speed by the number of nodes.
- For a restart, subtract the recovered simulation time. When combining
  segments, sum the advances and durations over the same nonoverlapping
  intervals. Check for repeated steps and timer resets.
- Prefer cumulative measurements over instantaneous rates. Keep full
  precision during calculation and round the final speed to two decimals.
- For the finest spacing, divide the base spacing by the product of the
  refinement ratios down to the finest level actually used. Check the
  level count in the log. Exclude ghost zones when computing base spacing.

### CarpetX example

For the [Z4cowGPU Vista run](Q1/Z4cowGPU/q1-Z4cowGPU-N4-600M.par), the log
reports recovery at time zero. The final CarpetX performance block gives
`Simulation time` of 600 M and `total evolution time` of 15741.8 s.
This yields 137.21 M/h. With subcycling, multiplying iteration counts by
the coarse timestep can overstate the simulated time.

The domain spans 800 M with 240 base cells per axis. Levels 0 through 8
give eight factors of two, so the finest Δx/M is `800 / (240 × 2^8) = 5/384`.
Use the submitted run's own settings and counters for each new result.

## Add the result

1. Check for an existing entry for the same run. If it's already recorded,
   report that and avoid duplicating it.
2. Check the parfile for credentials or private information before copying.
   If needed, request a shareable version. When the contributor asks to
   attach waveform data, verify the time series belongs to the run and
   copy it unchanged alongside the parfile. Keep logs, checkpoints and
   other raw simulation output out of Git.
3. Copy the parfile unchanged to `Q1/<code>/`, creating the directory if
   needed. Reuse an identical file or choose a distinct filename if the
   contents differ. Preserve previous results.
4. Add one row using the [table template](Q1/README.md#add-a-run). Link
   the parfile relative to `Q1/README.md`. Include any public waveform or
   puncture track links the contributor provides for this run under
   [optional diagnostics](Q1/README.md#optional-diagnostics). Keep the
   evidence for the review summary so the table stays easy to scan.

## Verify and report

- Recalculate the speed, check the row against the source files and verify
  the link resolves to the submitted parfile.
- Inspect the diff and untracked files. Preserve unrelated changes.
- Show the contributor the proposed row, the source of the machine and
  node count, the timing calculation and any assumptions or uncertainties.
  Include the version source and spacing calculation when available.
- Leave committing, pushing and opening a pull request to the contributor
  unless they ask you to handle those steps.
