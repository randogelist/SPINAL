# SPINAL — `Spine_0001` Bottom layer

## Main commands

| Command | Meaning |
|---|---|
| `Init` | Recover the exact repository/branch state after rereading `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt`. |
| `local target <T>` | Set a branch-local target without replacing the project endpoint. |
| `parse` | Collect ordered input without repository or proof execution. |
| `Emit` | Remove only the latest uncompiled collected request. |
| `compile` | Process the collected buffer inside the authenticated scope; local Lean/Lake execution remains forbidden. |
| `compile branch` | Reconstruct an accessible branch's nodes, edges, evidence, obstructions, deltas, and CI receipts without Git mutation or local Lean. |
| `Commit` | Synchronize branch control files and indices, then commit and push the authenticated branch. |
| `CHANGE <G>` | Explicitly replace the project goal. No other command changes it. |
| `go on` | Continue the current work neutrally. It does not imply compilation, branch creation, or goal change. |
| `Sync Workflow` | Adopt current `main` workflow conventions while preserving branch mathematics and evidence. |
| `Reason Sync-Main` | Produce a non-mutating plan for integrating the branch into `main`. |
| `Sync Main` | Integrate selected branch material into `main`, followed by the required external re-audits. |
| `strengthen <rule>` | Create a strictly stronger rule while preserving prior guarantees and provenance. |
| `BRANCH-AUTHENTICATED` | Single-use authorization for one exact proposed branch, base revision, family, scope, endpoints, target, and merge destination. |

Verification modes:

```text
[fast]     changed-module diagnostics only; no Last-Good or evidence promotion
promotion  changed modules + branch root + exact-type + transitive-axiom audit
```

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
├── bridge_assembler/Spine_0001/top/...
├── seal/Spine_0001
└── archive/bridge_assembler/Spine_0001/...
```

The Bridge Assembler names above are planned only. None is authorized or created by this branch.

## Current Spine state

### Exact target

```lean
Spinal.Spine_0001.Bottom.T3RegularNonTimeAnalyticUnforcedNSE : Prop
```

For every positive viscosity, the target asks for a witnessed unforced periodic Navier–Stokes solution on the periodic cover of

```text
T³ = ℝ³ / ℤ³
```

carrying the initial datum, velocity, pressure, nonanalytic point and component, periodicity, admissibility, exact initial trace, closed-half-space `C∞` regularity, the positive-time NSE equations, and failure of right-time analyticity at `t = 0`.

### Bottom nodes

```text
A0  raw witnessed datum, velocity, pressure, point, and component
 │ E000
A1  periodic admissible data with exact initial trace
 │ E001
A2  closed-half-space classical C∞ regularity
 │ E002
A3  positive-time unforced incompressible NSE
 │ E003
A4  non-time-analyticity at the initial boundary
 │ E004
A5  exact witnessed T³ target
```

### Conditional closure

```lean
conditional_bottom_closure
  (e000 : A0 → A1)
  (e001 : A1 → A2)
  (e002 : A2 → A3)
  (e003 : A3 → A4)
  (e004 : A4 → A5) :
  A0 → A5
```

| Field | State |
|---|---|
| Nodes formalized | `6 / 6` |
| Exact adjacent signatures | `5 / 5` |
| Conditional composition | `A_TIER_CONDITIONAL` |
| Implemented bridges | `0 / 5` |
| Clicked chain | `FALSE` |
| Spine sealed | `FALSE` |

### External evidence

The exact source snapshot

```text
e8e2759d6d0ff6ab784d56384a45a197bd66bb20
```

was compiled and audited on the Netcup self-hosted runner through the pinned RH-Spine relay:

```text
Executor repository: randogelist/RH-Spine
Executor branch:     ci/persistent-verifier-cache
Executor commit:     c5ed018ff146b3fa7a6593b5b180b763da3ae3f9
Workflow run:        45287259711
Result:              PASS
Build time:          303 seconds
Audit time:          76 seconds
Root axioms:         [propext, Classical.choice, Quot.sound]
```

The audit established exactly:

```lean
Spinal.Spine_0001.Bottom.conditional_bottom_closure
  (e000 : E000) (e001 : E001) (e002 : E002)
  (e003 : E003) (e004 : E004) : A0 → A5
```

It did **not** establish any of `E000`–`E004`, `A0`, `A5`, a clicked chain, an unconditional theorem, or a sealed Spine.

Evidence receipt:

[`evidence/Spine_0001_BOTTOM_CONDITIONAL_CLOSURE.txt`](evidence/Spine_0001_BOTTOM_CONDITIONAL_CLOSURE.txt)

## CI routing diagnosis

The Netcup runner label set is:

```text
[self-hosted, linux, x64, rh-spine]
```

The runner is repository-scoped to `randogelist/RH-Spine`; therefore an identically labelled job inside `randogelist/SPINAL` cannot claim it and remains queued. The stale direct run was cancelled through the workflow concurrency group.

Current backend:

```text
SPINAL pinned snapshot
  → RH-Spine relay branch
  → repository-scoped Netcup runner
  → build and audit artifact
```

The direct SPINAL workflow is retained only as a skipped diagnostic pointer. No local Lean execution was performed.

## Next construction work

Each edge must move to its own separately authenticated Bridge Assembler branch. The next exact candidate is:

```text
bridge_assembler/Spine_0001/bottom/A0-to-A1
```

Its target would be exactly:

```lean
A0 → A1
```

No new branch is authorized by the conditional closure reported here.
