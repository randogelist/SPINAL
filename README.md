# SPINAL — `Spine_0001` Bottom layer

## Main commands

| Command | Meaning |
|---|---|
| `Init` | Recover the exact repository and branch state after rereading `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt`. |
| `local target <T>` | Set a branch-local target without replacing the project endpoint. |
| `parse` | Collect ordered input without repository or proof execution. |
| `Emit` | Remove only the latest uncompiled collected request. |
| `compile` | Process the collected buffer inside the authenticated scope; local Lean/Lake execution remains forbidden. |
| `compile branch` | Reconstruct an accessible branch's nodes, edges, evidence, obstructions, deltas, and CI receipts without Git mutation or local Lean. |
| `Commit` | Synchronize branch control files and indices, then commit and push the authenticated branch. |
| `CHANGE <G>` | Explicitly replace the project goal. No other command changes it. |
| `go on` | Continue current work neutrally. Netcup verification may be used while continuing, but this does not finalize a milestone. |
| `CI call <trigger-id>` | Run the final GitHub Actions certification for an exact trigger-ready bridge, clicked chain, endpoint realization, or seal candidate. |
| `Sync Workflow` | Adopt current `main` workflow conventions while preserving branch mathematics and evidence. |
| `Reason Sync-Main` | Produce a non-mutating plan for integrating the branch into `main`. |
| `Sync Main` | Integrate selected branch material into `main`, followed by required external re-audits. |
| `strengthen <rule>` | Create a strictly stronger rule while preserving prior guarantees and provenance. |
| `BRANCH-AUTHENTICATED` | Single-use authorization for one exact proposed branch, base revision, family, scope, endpoints, target, and merge destination. |

## Verification lanes

### Netcup work lane

Netcup may be invoked while constructing, debugging, amending, or continuing with `go on`.

It may compile candidates, return diagnostics, retain warm state, and report:

```text
NETCUP_WORK_PASS
TRIGGER_READY
```

These are working states only. A Netcup pass does not by itself authorize:

```text
CLOSED_UNCONDITIONAL
CLICKED_CHAIN
ENDPOINT_REALIZED
SPINE_SEALED
```

### Final trigger CI lane

Once a candidate trigger is complete, it is marked `TRIGGER_READY`. It is not yet called closed, clicked, realized, or sealed.

The explicit call is:

```text
CI call <trigger-id>
```

The final GitHub Actions run must pin the exact source revision and target, externally compile the canonical theorem, audit the exact type and transitive axioms, and record the run, job, artifact, and digest.

Only a successful `CI_CERTIFIED` event receives the green sign:

```text
🟢
```

Event-specific presentations are:

```text
🟢 ⟐              clicked chain
🟢 BRIDGE-CLOSED  unconditional bridge
🟢 ENDPOINT       realized endpoint
🟢 !=!            sealed Spine
```

No green sign is permitted for queued, running, failed, cancelled, skipped, source-mismatched, or merely direct-Netcup runs.

Reserved verifier modes:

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
├── spine/Spine_0001/bottom              ← current clicked branch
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

The Bridge Assembler names are planned only. None was created or authorized by clicking this Spine.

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

The inputs are ordinary explicit structures, not typeclass premises. Nothing can be supplied invisibly.

### Clicked conditional root

```lean
Spinal.Spine_0001.Bottom.conditional_edge_chain_to_goal
  (ue000101 : UE000101Input)
  (ue000102 : UE000102Input)
  (ue000103 : UE000103Input)
  (ue000104 : UE000104Input)
  (ue000105 : UE000105Input) :
  A0 → A5
```

| Field | State |
|---|---|
| Nodes formalized | `6 / 6` |
| Exact adjacent signatures | `5 / 5` |
| Named A-Tierable inputs | `5 / 5` |
| Unknown structural gaps | `0` |
| Conditional composition | `A_TIER_CONDITIONAL` |
| Trigger ID | `TRG000001` |
| Trigger status | `CI_CERTIFIED` |
| Clicked chain | `TRUE` |
| Realized clicked chain | `FALSE` |
| Unconditional edges | `0 / 5` |
| Spine sealed | `FALSE` |

## Final CI evidence for `TRG000001`

The exact clicked-chain source snapshot was:

```text
db65a318ab3fb02831a9cf36c26da990511851e2
```

It compiled and passed the exact theorem and transitive-axiom audit in GitHub Actions on the Netcup runner through the pinned RH-Spine relay:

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

Therefore the valid final presentation for this trigger is:

# 🟢 ⟐

Line accounting distinguishes physical lines from the canonical SPINAL delta:

```text
                              Physical   Canonical nonblank/noncomment
ConditionalEdgeInputs.lean        56                 28
ClickedChain.lean                  22                 17
Total                              78                 45V
```

Evidence:

- [`Spinal/Registry/TRIGGER_EVENTS.json`](Spinal/Registry/TRIGGER_EVENTS.json)
- [`evidence/Spine_0001_BOTTOM_CLICKED_CHAIN.txt`](evidence/Spine_0001_BOTTOM_CLICKED_CHAIN.txt)
- [`Spinal/Spines/Spine_0001/Bottom/EVIDENCE.json`](Spinal/Spines/Spine_0001/Bottom/EVIDENCE.json)
- [`Spinal/Spines/Spine_0001/Bottom/CONDITIONAL_ENDPOINTS.json`](Spinal/Spines/Spine_0001/Bottom/CONDITIONAL_ENDPOINTS.json)

## Evidence boundary

The chain is clicked because every structural edge is represented by a named A-Tierable input and the integrated conditional composition passed final CI certification.

It does **not** prove:

```text
A0
E000
E001
E002
E003
E004
A5
```

Therefore:

```text
CLICKED_CHAIN          = TRUE
REALIZED_CLICKED_CHAIN = FALSE
SPINE_SEALED           = FALSE
```

## CI routing

The Netcup runner is repository-scoped to `randogelist/RH-Spine`, so direct self-hosted jobs in `randogelist/SPINAL` cannot claim it. The active route is:

```text
SPINAL pinned snapshot
  → RH-Spine relay branch
  → GitHub Actions job on the Netcup runner
  → Lean build and exact audit
  → evidence artifact
```

No local Lean execution was performed.

## Next construction work

The five conditional endpoint inputs can now be discharged independently by one-edge Bridge Assemblers. During their construction, direct Netcup verification is allowed. When an edge reaches `TRIGGER_READY`, it must receive a separate final `CI call <trigger-id>` before it may be called `CLOSED_UNCONDITIONAL` or receive `🟢 BRIDGE-CLOSED`.

The first candidate is:

```text
bridge_assembler/Spine_0001/bottom/A0-to-A1
```

with exact target:

```lean
A0 → A1
```

Creating it requires a new exact branch request and `BRANCH-AUTHENTICATED`.
