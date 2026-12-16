# Provenance: BW, LeanBSSNMoL, RK4-2(3), 1 node

The run behind [bw-LeanBSSNMoL-N1-rk423.par](bw-LeanBSSNMoL-N1-rk423.par): Slurm job 240673 on the Rostam cluster
(Center for Computation & Technology, LSU), simulation `tm-rk423-45-new`,
15 December 2026, 17:59:41 to 18:17:03 CST.

## Files

| File | What it is |
| --- | --- |
| [bw-LeanBSSNMoL-N1-rk423.par](bw-LeanBSSNMoL-N1-rk423.par) | The parameter file exactly as the run read it. |
| [bw-LeanBSSNMoL-N1-rk423.th](bw-LeanBSSNMoL-N1-rk423.th) | The thornlist the executable was built from (43 thorns). |
| [bw-LeanBSSNMoL-N1-rk423.cfg](bw-LeanBSSNMoL-N1-rk423.cfg) | The option list stored in the build configuration (`configs/brill/OptionList`). |
| [bw-LeanBSSNMoL-N1-rk423-psi4/](bw-LeanBSSNMoL-N1-rk423-psi4/) | All Ψ₄ multipoles the run wrote, unchanged. |

The parameter file is identical in its settings to
`par/csamr-2920/wide15/tm-rk423-45.par` in einsteinexamples commit `1ecaf85`
(branch `feature/time-integrators`). The two differ only in two header comments,
which were reworded after the run, and in `TerminationTrigger::max_walltime`,
which SimFactory rewrites to the job's walltime (1.5 h here). The option list is
the copy the configuration was created with. It differs from the
`rostam.cfg` in later SimFactory revisions.

## Source code

The executable was built from these repositories. Every tracked file in all
fourteen checkouts on Rostam was compared by MD5 with the commits below:
18,481 files, all identical. The `feature/time-integrators` branches carry
the time-integrator work this run depends on (RK4-2(3), Hermite dense output
in Carpet). All the commits below are public.

| Repository | Branch | Commit | Thorns used |
| --- | --- | --- | --- |
| [flesh](https://bitbucket.org/cactuscode/cactus) | `feature/time-integrators` | [`a5af5b233915f13e9f5ae1545d01e70ae9393990`](https://bitbucket.org/cactuscode/cactus/commits/a5af5b233915f13e9f5ae1545d01e70ae9393990) | Cactus flesh |
| [Carpet](https://github.com/einsteintoolkit/Carpet) | `feature/time-integrators` | [`20803d26b29ed9e2139dcc07cd39398250fe5fdb`](https://github.com/einsteintoolkit/Carpet/commit/20803d26b29ed9e2139dcc07cd39398250fe5fdb) | Carpet, CarpetIOASCII, CarpetIOBasic, CarpetInterp, CarpetLib, CarpetReduce, CarpetRegrid2, CycleClock, LoopControl, Timers |
| [cactusbase](https://bitbucket.org/cactuscode/cactusbase) | `feature/time-integrators` | [`85dcf614d28ed4748782fe9e723011863f76f1a3`](https://bitbucket.org/cactuscode/cactusbase/commits/85dcf614d28ed4748782fe9e723011863f76f1a3) | Boundary, CartGrid3D, CoordBase, Fortran, IOUtil, InitBase, SymBase, Time |
| [cactuselliptic](https://bitbucket.org/cactuscode/cactuselliptic) | `feature/time-integrators` | [`ec211546c1f45c4667cf2b0de8e45fd7ba8e7165`](https://bitbucket.org/cactuscode/cactuselliptic/commits/ec211546c1f45c4667cf2b0de8e45fd7ba8e7165) | EllBase, EllSOR |
| [cactusnumerical](https://bitbucket.org/cactuscode/cactusnumerical) | `feature/time-integrators` | [`c4216ce3d9ab5826b7466748e528b787dbaa66ce`](https://bitbucket.org/cactuscode/cactusnumerical/commits/c4216ce3d9ab5826b7466748e528b787dbaa66ce) | Dissipation, LocalInterp, LocalReduce, MoL, SpaceMask, SphericalSurface, SummationByParts |
| [cactusutils](https://bitbucket.org/cactuscode/cactusutils) | `master` | [`fddaed620cf48db1df992298f209222ea794ce7a`](https://bitbucket.org/cactuscode/cactusutils/commits/fddaed620cf48db1df992298f209222ea794ce7a) | NaNChecker, TerminationTrigger, TimerReport, Vectors |
| [einsteinanalysis](https://bitbucket.org/einsteintoolkit/einsteinanalysis) | `feature/time-integrators` | [`07d09875ba71d5f16f16766a5f1f2692f0d1bdf3`](https://bitbucket.org/einsteintoolkit/einsteinanalysis/commits/07d09875ba71d5f16f16766a5f1f2692f0d1bdf3) | Multipole, WeylScal4 |
| [einsteinbase](https://bitbucket.org/einsteintoolkit/einsteinbase) | `feature/time-integrators` | [`d2693062982c92becc15454a15ec5eade6ec4eef`](https://bitbucket.org/einsteintoolkit/einsteinbase/commits/d2693062982c92becc15454a15ec5eade6ec4eef) | ADMBase, CoordGauge, StaticConformal, TmunuBase |
| [einsteinevolve](https://bitbucket.org/einsteintoolkit/einsteinevolve) | `master` | [`25f1178eb3c2aedfcc92cc460cd2834c6d7369ed`](https://bitbucket.org/einsteintoolkit/einsteinevolve/commits/25f1178eb3c2aedfcc92cc460cd2834c6d7369ed) | NewRad |
| [einsteininitialdata](https://bitbucket.org/einsteintoolkit/einsteininitialdata) | `feature/time-integrators` | [`cbbedab32d6a78398ab8e5c205c149aa9d4efb7e`](https://bitbucket.org/einsteintoolkit/einsteininitialdata/commits/cbbedab32d6a78398ab8e5c205c149aa9d4efb7e) | IDBrillData |
| [lean_public](https://bitbucket.org/canuda/lean_public) | `feature/time-integrators` | [`a3514189308e4a2d24484c9eabb25c9b5e4f6ed1`](https://bitbucket.org/canuda/lean_public/commits/a3514189308e4a2d24484c9eabb25c9b5e4f6ed1) | LeanBSSNMoL |
| [numerical](https://bitbucket.org/cactuscode/numerical) | `master` | [`535f5975d3ee289400c10c7d761035c63a594a87`](https://bitbucket.org/cactuscode/numerical/commits/535f5975d3ee289400c10c7d761035c63a594a87) | AEILocalInterp |
| [Kranc](https://github.com/ianhinder/Kranc) | `master` | [`b4b2b40103a706a29f8f6b3910110a30afff75aa`](https://github.com/ianhinder/Kranc/commit/b4b2b40103a706a29f8f6b3910110a30afff75aa) | GenericFD |
| [ExternalLibraries-MPI](https://github.com/EinsteinToolkit/ExternalLibraries-MPI) | `master` | [`8f1b760e35aa8815852e55cdb41779f4583da28f`](https://github.com/EinsteinToolkit/ExternalLibraries-MPI/commit/8f1b760e35aa8815852e55cdb41779f4583da28f) | MPI |

SimFactory: simfactory2 `3044980e54e39fa0baadefb8cf5be82b2a872a95`.
Executable `cactus_brill`, MD5 `5d58deb3941cc85047060c8a66349134`, built 2026-12-15 14:59 CST.

## Machine

| Item | Value |
| --- | --- |
| Machine | Rostam, partition `medusa` |
| Node | medusa06.rostam.cct.lsu.edu (1 node, allocated exclusively) |
| CPU | 2 × Intel Xeon Gold 6148, 2.40 GHz, 20 cores each, 1 thread per core (40 cores) |
| Memory | 92 GiB |
| OS | AlmaLinux 9.6 (Sage Margay), kernel 5.14.0-570.37.1.el9_6.x86_64 |
| C library | GNU libc 2.34 |
| Launch | 8 MPI ranks × 1 OpenMP thread (`srun -n 8`, `OMP_NUM_THREADS=1`) |

## Compilers and libraries

| Item | Value |
| --- | --- |
| C | `/usr/bin/gcc`, GCC 11.5.0 20240719 (Red Hat 11.5.0-5) |
| C++ | `/usr/bin/g++`, GCC 11.5.0 20240719 (Red Hat 11.5.0-5), `-std=c++17` |
| Fortran | `/usr/bin/gfortran`, GNU Fortran 11.5.0 20240719 (Red Hat 11.5.0-5) |
| Optimisation | `-O2`, AVX-512 (`-mavx512f -mavx512cd -mavx512bw -mavx512dq -mavx512vl -mfma`), OpenMP on |
| MPI | Open MPI 4.0.6, built with GCC 11.5.0 |

Versions were read on medusa06 itself.

## Timing

From the run's TimerReport (`gettimeofday` column):

- Initialization (`CCTK_STARTUP` through `CCTK_POSTRESTRICTINITIAL`, which includes the Brill elliptic solve): 1.932 s.
- Whole simulation: 1039.594 s.
- Evolution: 1039.594 − 1.932 = 1037.662 s, from t = 0 to t = 40.05 (356 iterations of the finest step, 0.1125).

speed = 3600 × 40.05 / 1037.662 = **138.95** simulation time units per wall-clock hour.

Slurm's elapsed time for the job is 00:17:22 (1042 s), which includes process
start-up. Using it instead would give 138.37.
