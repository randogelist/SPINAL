# Fefferman-B periodic shear reconstruction proposal

Status: `BRANCH_REQUEST_READY`  
Observer: `OBS000001`  
No branch or CI job has been created.

## Source pin

- Repository: `randogelist/Methlib`
- Branch: `main`
- Revision: `4813604a46179c745b82f51bee51a186e9f4cc2d`
- Folder: `NSE_ABCD_UNCONDITIONAL_IMPLICATION/v0_25_0/Fefferman_B_D_ostruct`
- Ordered modules: 17
- Historical verification: native Windows Lean 4.33.0 run `r-14451-13052-25954`, `RUN=PASS`
- Historical theorem-level audits: 32
- Historical root axioms: `[propext, Classical.choice, Quot.sound]`

The historical receipt is provenance. SPINAL will require a new source-matched external build before assigning any current verification status.

## Exact source root

```lean
CondFeffB.COND_FEFF_B_OBSTRUCT :
  ¬ Fefferman.B Fefferman.ConcreteReal.realAnalysis
```

Supporting exact endpoints include:

```lean
CondFeffB.shearDatum_admissible
CondFeffB.shearTrace_not_analytic
CondFeffB.candidate_origin_eq_shear
CondFeffB.shearDatum_no_periodic_witness
CondFeffB.periodic_endpoint_obstruct
Fefferman.ConcreteReal.PERIODIC_ZERO_FORCE_GLOBAL_REGULARITY_IFF_B
```

## Explicit Fourier shear

For viscosity `ν > 0`, the first velocity component is

```text
Σ_{k≥1} exp(-k) exp(-4π² ν k² t) cos(2π k x₂)
```

and the other velocity components and pressure are zero. The initial datum is analytic in space. The heat damping gives positive-time regular evolution, while the right time derivatives at the origin grow through the moments

```text
(4π²ν)^m Σ_{k≥1} k^(2m) exp(-k),
```

which violate every factorial-geometric analytic bound.

## Endpoint requests

### `RegularHeatShear`

Package the exact named properties already present in Methlib:

- `shearDatum_admissible`;
- `shearVelocity_periodic`;
- `shearVelocity_initial`;
- `shearVelocity_continuousOn`;
- `shearProfile_contDiff_two`;
- `shearProfile_hasDerivAt_time`;
- `abs_shearSlope_le`.

### `RegularNonTimeAnalyticPeriodicShear`

Extend `RegularHeatShear` with:

```lean
¬ AnalyticWithinAt ℝ
    (fun t => shearProfile ν t 0)
    (Set.Ici 0) 0
```

using:

```lean
PeriodicShear.moment_no_factorial_bound
CondFeffB.abs_shearTraceJet_eq_moment
CondFeffB.analyticRight_normalized_bound
CondFeffB.shearTrace_not_analytic
```

The exact all-order `C∞` strengthening is not yet selected as the first SPINAL endpoint. It may be requested later without changing the finite regularity reconstruction route.

## Eight bridge targets

| Edge | Source | Destination | Main source modules |
|---|---|---|---|
| `E000` | `B000` | `B001` | `PeriodicShearProfile` |
| `E001` | `B001` | `B002` | `PeriodicShearHeat` |
| `E002` | `B002` | `B003` | `PeriodicShearGrowth` |
| `E003` | `B003` | `B004` | `PeriodicShearTrace` |
| `E004` | `B004` | `B005` | `PeriodicShearAnalytic`, root composition |
| `E005` | `B005` | `T002` | energy, flux, momentum, comparison modules |
| `E006` | `T002` | `T001` | datum admissibility + root module |
| `E007` | `T001` | `T000` | periodic endpoint/B equivalence |

Each future assembler receives only its two pinned endpoint declarations and exact edge signature. Its final canonical Lean-line delta is measured independently.

## Parallel call-up experiment

After the eight bridge packages are externally verified, merged, assigned IDs, and archived, the seal branch will request all eight IDs in one manifest.

```text
MAX_PARALLEL_BRIDGE_WORKERS = 8
INTERNAL_LEAN_WORKERS_PER_BRIDGE = 1
```

The benchmark will record:

1. cache resolution per bridge;
2. cold or hot load/build duration per bridge;
3. wall-clock time for all eight parallel loads;
4. deterministic integrated composition duration;
5. exact root and transitive-axiom audit duration;
6. failures, invalidations, or source-pin mismatches.

## Fast CI experiment

The first source-compatible branch promotion establishes the persistent branch verifier instance. Subsequent amendments use changed-module-first verification.

The source was historically verified on Lean 4.33.0, whereas SPINAL currently pins Lean 4.33.1. The first external run must therefore classify compatibility rather than assume the historic build cache is reusable.

Success criteria:

```text
fast failed amendment returns structured diagnostics without rebuilding dependencies
fast successful amendment compiles only the affected module
promotion compiles the branch root and exact audit surface
Last-Good advances only after promotion
all eight archived bridge calls resolve at exact source/compiler/dependency pins
integrated root type and transitive axioms pass
```

The final report will state measured timings, cache behavior, every obstruction, and whether the full reconstruction and parallel call-up worked.

## Exact Observer branch request

```text
Repository: randogelist/SPINAL
Branch: observer/global/fefferman-b-regular-nontime-analytic
Base branch: main
Base revision: 4fa81da7f4ea9c1d5956b44ed125904c01c7f53d
Family: OBSERVER
Source: randogelist/Methlib@4813604a46179c745b82f51bee51a186e9f4cc2d
Target: define endpoint packets and validate the provisional eight-edge route
Merge destination: main observer registry/presentation only
Lean execution: none on Observer branch
Scope change requires reauthentication: true
Authorization state: awaiting BRANCH-AUTHENTICATED
```
