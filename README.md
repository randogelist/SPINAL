# SPINAL — `Spine_0001` Bottom layer

## Main commands

| Command | Meaning |
|---|---|
| `Init` | Recover the exact repository and branch state after rereading `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt`. |
| `local target <T>` | Set a branch-local target without replacing the project endpoint. |
| `parse` | Collect ordered input without repository or proof execution. |
| `Emit` | Remove only the latest uncompiled collected request. |
| `compile` | Process the collected buffer inside the authenticated scope; local Lean/Lake execution remains forbidden. |
| `compile branch` | Reconstruct an accessible branch's nodes, edges, evidence, obstructions, deltas, and receipts without Git mutation or local Lean. |
| `Commit` | Synchronize branch control files and indices, then commit and push the authenticated branch. |
| `CHANGE <G>` | Explicitly replace the project goal. No other command changes it. |
| `go on` | Continue current work neutrally. Prepare source for WSL-Leaner on E:. |
| `CI call <trigger-id>` | Read the existing exact-source receipt and report whether it matches the trigger. |
| `Sync Workflow` | Adopt current `main` workflow conventions while preserving branch mathematics and evidence. |
| `Reason Sync-Main` | Produce a non-mutating plan for integrating the branch into `main`. |
| `Sync Main` | Integrate selected branch material into `main`, followed by required external re-audits. |
| `strengthen <rule>` | Create a strictly stronger rule while preserving prior guarantees and provenance. |
| `BRANCH-AUTHENTICATED` | Single-use authorization for one exact proposed branch, base revision, family, scope, endpoints, target, and merge destination. |

## Verification architecture

Use [CI_ROUTING.json](CI_ROUTING.json) for new provider work on WSL-Leaner. The native cache on E: holds generated binaries. GitHub artifact uploads and Netcup dispatch are disabled.

## Branch structure

```text
main
│
├── observer/global/fefferman-b-regular-nontime-analytic
│
├── spine/Spine_0001/bottom              ← current branch
├── spine/Spine_0001/top                 ← not created
│
├── bridge_assembler/Spine_0001/bottom/A0-to-A1
├── bridge_assembler/Spine_0001/bottom/A1-to-A2
├── bridge_assembler/Spine_0001/bottom/A2-to-A3
├── bridge_assembler/Spine_0001/bottom/A3-to-A4
├── bridge_assembler/Spine_0001/bottom/A4-to-A5
│
├── seal/Spine_0001
└── archive/bridge_assembler/Spine_0001/...
```

The Bridge Assembler names are planned only. None was created or authorized by
clicking this Spine.

## Current Spine state

### Exact target

```lean
Spinal.Spine_0001.Bottom.T3RegularNonTimeAnalyticUnforcedNSE : Prop
```

For every positive viscosity, the target asks for a witnessed unforced periodic
Navier–Stokes solution on the periodic cover of

```text
T³ = ℝ³ / ℤ³
```

carrying the initial datum, velocity, pressure, nonanalytic point and
component, periodicity, admissibility, exact initial trace, closed-half-space
`C∞` regularity, the positive-time NSE equations, and failure of right-time
analyticity at `t = 0`.

### Nodes and exact edges

```text
A0  raw witnessed datum, velocity, pressure, point, and component
 │ E000 : A0 → A1
A1  periodic admissible data with exact initial trace
 │ E001 : A1 → A2
A2  closed-half-space classical C∞ regularity
 │ E002 : A2 → A3
A3  positive-time unforced incompressible NSE
 │ E003 : A3 → A4
A4  non-time-analyticity at the initial boundary
 │ E004 : A4 → A5
A5  exact witnessed T³ target
```

### Named A-Tierable inputs

Every unresolved edge has one explicit indexed input:

| Endpoint ID | Exact statement | Realization |
|---|---|---|
| `UE000101@1` | `A0 → A1` | Pending Bridge Assembler |
| `UE000102@1` | `A1 → A2` | Pending Bridge Assembler |
| `UE000103@1` | `A2 → A3` | Pending Bridge Assembler |
| `UE000104@1` | `A3 → A4` | Pending Bridge Assembler |
| `UE000105@1` | `A4 → A5` | Pending Bridge Assembler |

The inputs are ordinary explicit structures, not typeclass premises. Nothing
can be supplied invisibly.

### Conditional root

```lean
Spinal.Spine_0001.Bottom.conditional_edge_chain_to_goal
  (ue000101 : UE000101Input)
  (ue000102 : UE000102Input)
  (ue000103 : UE000103Input)
  (ue000104 : UE000104Input)
  (ue000105 : UE000105Input) :
  A0 → A5
```

| Field | Current state |
|---|---|
| Nodes formalized | `6 / 6` |
| Exact adjacent signatures | `5 / 5` |
| Named A-Tierable inputs | `5 / 5` |
| Unknown structural gaps | `0` |
| Mathlib umbrella import | Removed |
| Current trigger | `TRG000002` |
| Current trigger status | `WORKING` |
| Current chain | `CLICK_CANDIDATE` |
| Last-good clicked chain | `TRUE` |
| Realized clicked chain | `FALSE` |
| Unconditional edges | `0 / 5` |
| Spine sealed | `FALSE` |

## Mathlib cutout

The endpoint's direct Mathlib dependency boundary is:

```lean
Spinal.Spines.Spine_0001.Bottom.MathlibCutout
```

Its present candidate imports are:

```lean
Mathlib.Algebra.BigOperators.Group.Finset.Basic
Mathlib.Analysis.Calculus.ContDiff.Defs
Mathlib.Analysis.Calculus.Deriv.Basic
```

The exact specification is recorded in:

```text
Spinal/Spines/Spine_0001/Bottom/MATHLIB_CUTOUT.json
```

The current cutout requires a source-matched, authorized check before it can be promoted from `CLICK_CANDIDATE`
to `CLICKED_CHAIN`.

## Last-good evidence

The last-good clicked-chain source snapshot was:

```text
db65a318ab3fb02831a9cf36c26da990511851e2
```

It compiled and passed the exact theorem and transitive-axiom audit on the
Netcup runner through the historical RH-Spine relay:

```text
Executor repository: randogelist/RH-Spine
Executor branch:     ci/persistent-verifier-cache
Executor commit:     6c96eb87b86e4fb68ffdc5ff42cc596c994d4c62
Workflow run:        45289608209
Job:                 138094697695
Result:              PASS
Dependency stage:    88 seconds
Build:               309 seconds
Audit:               58 seconds
Root axioms:         [propext, Classical.choice, Quot.sound]
```

The historical valid presentation for that exact source revision remains:

```text
🟢 ⟐
```

It does not automatically transfer to the later Mathlib-cutout revision.

Evidence:

- [`Spinal/Registry/TRIGGER_EVENTS.json`](Spinal/Registry/TRIGGER_EVENTS.json)
- [`evidence/Spine_0001_BOTTOM_CLICKED_CHAIN.txt`](evidence/Spine_0001_BOTTOM_CLICKED_CHAIN.txt)
- [`Spinal/Spines/Spine_0001/Bottom/EVIDENCE.json`](Spinal/Spines/Spine_0001/Bottom/EVIDENCE.json)
- [`Spinal/Spines/Spine_0001/Bottom/CONDITIONAL_ENDPOINTS.json`](Spinal/Spines/Spine_0001/Bottom/CONDITIONAL_ENDPOINTS.json)

## Evidence boundary

Neither the historical clicked chain nor the current click candidate proves:

```text
A0
E000
E001
E002
E003
E004
A5
```

Therefore the current branch remains:

```text
CLICK_CANDIDATE       = TRUE
CLICKED_CHAIN         = FALSE
REALIZED_CLICKED_CHAIN = FALSE
SPINE_SEALED          = FALSE
```

## Current obstruction

The project is waiting for its WSL-Leaner dispatch route and matching evidence.

## Next construction work

After the current cutout receives authorized exact-source verification, the five conditional endpoint inputs can be discharged
independently by one-edge Bridge Assemblers.

The first candidate is:

```text
bridge_assembler/Spine_0001/bottom/A0-to-A1
```

with exact target:

```lean
A0 → A1
```

Creating it requires a new exact branch request and `BRANCH-AUTHENTICATED`.
