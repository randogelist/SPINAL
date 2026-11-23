# SPINAL architecture draft

## Control plane

`main` is the truthful presentation and workflow-definition surface. It stores registries and stable interfaces, but not unfinished construction payloads.

## Observer layer

Observer branches are non-verifying B-tier research branches used to derive possible novel routes toward closure.

Canonical observer branch families are:

```text
observer/global/<route-name>
observer/Spine_NNNN/top/<route-name>
observer/Spine_NNNN/bottom/<route-name>
observer/Spine_NNNN/junction/<route-name>
```

An observer reads pinned project state and may use the current registries, pinned Spine revisions, indexed identities and endpoints, archived bridges, historical evidence, and obstruction reports.

The observer derives an ordered candidate route in native mathematical language. It identifies nodes, exact intended edge directions, possible tools, unresolved premises, A-Tierability, prospective Lean deltas, the first derivation obstruction, and exact branch requests for accepted construction work.

Observer derivation follows the first-obstruction rule:

```text
DERIVE EXACT PROPOSED CHAIN
→ VALIDATE EACH EDGE IN ORDER
→ STOP AT FIRST UNRESOLVED DERIVATION OBSTRUCTION
→ REPORT BLOCKED EDGE, CAUSE, AND UNRESOLVED REQUIREMENT
```

Observer status vocabulary:

```text
OBSERVING
B_TIER_ROUTE_CANDIDATE
B_TIER_CLICK_CANDIDATE
ENDPOINT_REQUEST_READY
BRANCH_PROPOSAL_READY
PROMOTED_TO_CONSTRUCTION
OBSTRUCTED
REJECTED
ARCHIVED
```

A B-tier candidate never implies Lean closure, bridge closure, A-tier evidence, clicked status, or a sealed Spine.

## Spine geometry

A Spine is split into two layers:

```text
B000 → B001 → ... → Bm → Tn → ... → T001 → T000
```

- Bottom-Level nodes are indexed by Lean lines required to acquire the theorem from the declared anchor.
- Top-Level nodes are indexed by Lean lines remaining from the theorem to the target.
- A junction bridge connects the current Bottom frontier to the current Top frontier.

## Bridge assemblers

A Bridge Assembler receives only:

1. source endpoint declaration;
2. destination endpoint declaration;
3. exact required signature `source → destination`;
4. pinned source revisions.

A Bridge Assembler constructs exactly one edge. Once its mathematical candidate is complete it becomes `TRIGGER_READY`, not yet `CLOSED_UNCONDITIONAL`. Only the final CI certification run may promote it to `CLOSED_UNCONDITIONAL`, after which it is merged, assigned a bridge ID, and archived.

## Reusable tools

- `IDNNNNNN@v`: potentially useful identity package.
- `UENNNNNN@v`: endpoint tool, possibly A-Tierable before realization.
- `BRNNNNNN@v`: frozen unconditional bridge package.

## Two verification lanes

SPINAL separates rapid construction verification from final milestone certification.

### 1. Netcup work lane

The Netcup Lean environment may be invoked while constructing, amending, debugging, or continuing with `go on`.

It may:

```text
compile microscopic candidates
compile changed modules
return errors and diagnostics
retain warm dependency and project state
confirm intermediate exact types
identify that a trigger candidate is ready
```

Its statuses include:

```text
WORKING
NETCUP_WORK_PASS
TRIGGER_READY
```

A direct Netcup pass is useful working evidence, but it does not itself authorize a final project milestone:

```text
NETCUP_WORK_PASS
  does not imply
CLOSED_UNCONDITIONAL
CLICKED_CHAIN
ENDPOINT_REALIZED
SPINE_SEALED
```

No green sign is emitted from the work lane.

### 2. Final trigger CI lane

Trigger-event kinds are:

```text
BRIDGE_CLOSURE
CLICKED_CHAIN
ENDPOINT_REALIZATION
SPINE_SEAL
```

Once construction reaches the exact candidate, the event is marked:

```text
TRIGGER_READY
```

It is still not called closed, clicked, realized, or sealed. When final certification is explicitly called, SPINAL performs:

```text
pin exact source revision
pin event ID, target theorem, and expected exact type
invoke GitHub Actions CI
externally compile the canonical target
run exact-type audit
run transitive-axiom audit
record dependency/toolchain pins
record run, job, artifact, and digest
promote only on success
```

The canonical explicit command is:

```text
CI call <trigger-id>
```

Equivalent explicit instructions to finalize or certify a named trigger have the same meaning.

Trigger states are:

```text
OPEN
WORKING
TRIGGER_READY
CI_REQUESTED
CI_RUNNING
CI_FAILED
CI_CERTIFIED
```

Only `CI_CERTIFIED` allows the final semantic milestone to be asserted.

## Green-sign discipline

The general final certification sign is:

```text
🟢
```

It may be emitted only when the exact trigger source and target have passed the final GitHub Actions CI run and the immutable evidence receipt has been recorded.

Event-specific presentations are:

```text
🟢 ⟐              CI-certified clicked chain
🟢 BRIDGE-CLOSED  CI-certified unconditional bridge
🟢 ENDPOINT       CI-certified endpoint realization
🟢 !=!            CI-certified integrated sealed Spine
```

The sign is forbidden while the final event run is queued, pending, running, skipped, cancelled, or failed, and is also forbidden for source or target mismatches and missing axiom audits.

## Clicked chain

A chain is clicked when every structural edge exists in Lean, every remaining assumption is an explicit indexed A-Tierable endpoint, there is no unknown structural gap, and the exact integrated conditional root has passed the final trigger CI lane.

```text
B_TIER_CLICK_CANDIDATE
  does not imply
CLICKED_CHAIN

NETCUP_WORK_PASS
  does not imply
CLICKED_CHAIN

TRIGGER_READY
  does not imply
CLICKED_CHAIN

CLICKED_CHAIN
  does not imply
A_TIER_UNCONDITIONAL, REALIZED_CLICKED_CHAIN, or SPINE_SEALED
```

The click sign is:

```text
⟐
```

For final presentation it is paired with the green certification sign:

```text
🟢 ⟐
```

`!=!` remains reserved for an integrated sealed Spine, and likewise requires its own final CI certification before presentation as `🟢 !=!`.

## Lean line delta

For active construction:

```text
Δchange = added Lean lines + deleted Lean lines
```

For a frozen edge:

```text
Δedge = canonical project-owned Lean lines uniquely required by that edge
```

Observer branches may record only estimated prospective deltas:

```text
Δestimate = estimated Lean lines for a proposed edge or route
```

An observer estimate is marked `E`; it becomes prepared or verified only on a construction branch.

## Branch authentication

Every future branch must be proposed with exact name, base revision, role, endpoints, target, and merge destination. New branch creation is authorized by the user signal `BRANCH-AUTHENTICATED`.
