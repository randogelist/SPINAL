# Observer routes

Observers are SPINAL's B-tier route-discovery layer. They can inspect sources, define endpoint requests, order candidate nodes, reason edge-by-edge, classify assumptions, estimate Lean deltas, and prepare construction-branch proposals. They cannot claim Lean closure or create branches without `BRANCH-AUTHENTICATED`.

## Current state

- Active observer branches: **0**
- Registered observer proposals: **1**
- Registered route candidates: **1**
- B-tier click candidates: **0**
- Endpoint requests: **2**
- Construction-branch proposals: **1**
- Recorded first obstructions: **1**

## `OBS000001` — Fefferman-B regular/non-time-analytic shear

Proposed branch:

```text
observer/global/fefferman-b-regular-nontime-analytic
```

Status:

```text
BRANCH_REQUEST_READY
AWAITING_BRANCH_AUTHENTICATION
```

The source is the Methlib folder:

```text
NSE_ABCD_UNCONDITIONAL_IMPLICATION/v0_25_0/Fefferman_B_D_ostruct
```

at Methlib revision `4813604a46179c745b82f51bee51a186e9f4cc2d`.

This is a **Fefferman-B** source, not Fefferman-A. Its exact root is:

```lean
CondFeffB.COND_FEFF_B_OBSTRUCT :
  ¬ Fefferman.B Fefferman.ConcreteReal.realAnalysis
```

The proposed observer will extract the explicit periodic heat shear as the Bottom frontier, then retain the package-level obstruction as a short Top suffix.

### First obstruction

The source proves the components and final root, but does not expose one named theorem whose exact type is “a regular periodic NSE shear with a non-analytic initial time germ.” Before constructing a Spine we must select the precise regularity bundle.

The immediately source-supported packet is:

- admissible periodic initial datum;
- periodic velocity and exact initial trace;
- closed-half-space continuity;
- spatial `C²` slices for nonnegative time;
- positive-time heat evolution;
- uniform spatial slope bound;
- failure of right-time analyticity at `t = 0`.

A stronger all-order `C∞` endpoint remains a separate extraction target.

### Provisional eight-edge route

```text
B000  pinned source baseline and explicit Fourier definitions
  │ E000  profile, initial trace, periodicity, admissibility
  ▼
B001  admissible periodic shear datum
  │ E001  regular heat-shear declarations
  ▼
B002  regular periodic heat shear
  │ E002  moment growth defeats factorial-geometric bounds
  ▼
B003  regular shear + moment obstruction
  │ E003  right time jets equal Fourier moments
  ▼
B004  regular shear + exact jet identity
  │ E004  analytic germ bound contradicts moment growth
  ▼
B005  regular periodic shear with non-analytic initial time trace
  │ E005  periodic energy comparison forces every package candidate to share the trace
  ▼
T002  no analytic periodic package witness for shearDatum
  │ E006  use admissibility to negate the universal periodic endpoint
  ▼
T001  ¬ PeriodicZeroForceGlobalRegularity
  │ E007  transport through PERIODIC_ZERO_FORCE_GLOBAL_REGULARITY_IFF_B
  ▼
T000  ¬ Fefferman.B realAnalysis
```

The route is deliberately eight edges wide at archive time. Once all eight edge packages are frozen, the seal experiment can request all eight `BRxxxxxx@version` IDs and exercise the full eight-slot parallel loader before the deterministic integrated root audit.

No edge above is currently registered as Lean-closed in SPINAL.

## Promotion path

```text
BRANCH-AUTHENTICATED for OBS000001
→ create Observer branch
→ define exact endpoint packets
→ validate route until the first true mathematical obstruction
→ request authenticated Top/Bottom Spine branches
→ request authenticated one-edge Bridge Assembler branches
→ externally verify and archive bridges
→ call up to eight bridge IDs in parallel
→ run integrated seal audit
→ publish timing and success/failure commentary
```
