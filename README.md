# SPINAL

SPINAL is a proof-construction architecture for managing Lean theorem chains as nodes, edges, reusable endpoint tools, bridge assemblers, observer routes, and auditable seals. This repository currently contains only the synthetic learning project `DUMMY-CLICK-0000`; it makes no substantive mathematical claim and has no CI configured yet.

## Main commands

| Command | Meaning |
|---|---|
| `Init` | Resolve the repository and branch, reread `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt`, then recover the project goal, active Spines, nodes, edges, endpoint tools, bridge evidence, observer routes, archives, and verifier state. |
| `local target <T>` | Set the current branch-local or mesoscopic target without changing the project endpoint. |
| `parse` | Enter ordered collection mode. Inputs are recorded without executing proof, CI, or repository actions. |
| `Emit` | Remove only the latest uncompiled collected request while preserving the earlier buffer and recovered state. |
| `compile` | Leave collection mode and process the buffered requests inside the active scope. It does not authorize local Lean execution. |
| `compile branch` | Reconstruct an accessible branch's targets, Spine, evidence, obstructions, statuses, route candidates, and line deltas without Lean execution, Git mutation, or goal change. |
| `Commit` | Synchronize the control documents and indices, then commit and push the current authenticated branch. |
| `CHANGE <G>` | Explicitly replace the project goal and reassess the active scope. No other command changes the project goal. |
| `go on` | Continue the current work neutrally. It does not imply compilation, branch creation, or goal change. |
| `Sync Workflow` | Adopt the latest workflow conventions from `main` while preserving the branch's mathematics, target, evidence, and route. |
| `Reason Sync-Main` | Produce a non-mutating plan for integrating a branch into `main`, including what to preserve, merge, supersede, or leave branch-local. |
| `Sync Main` | Integrate selected branch mathematics into `main`; changed canonical routes still require post-integration verification and audit. |
| `strengthen <rule>` | Create a strictly stronger version of a named rule while preserving the prior guarantees and provenance. |
| `BRANCH-AUTHENTICATED` | Single-use authorization for one exact proposed branch, base revision, family, scope, endpoints, target, and merge destination. Material scope changes require renewed authentication. |

Reserved verification markers:

- A commit marked `[fast]` means changed-module diagnostics only; it cannot promote Last-Good or mathematical evidence.
- A promotion run means changed modules plus the canonical branch root, exact-type audit, transitive-axiom audit, and Last-Good promotion.
- These semantics are defined for the future persistent verifier; CI is not configured in this repository yet.

## Branch structure

```text
main
│
├── observer/global/<route-name>
├── observer/Spine_NNNN/top/<route-name>
├── observer/Spine_NNNN/bottom/<route-name>
├── observer/Spine_NNNN/junction/<route-name>
│
├── identity_register
├── unconditional_endpoints
│
├── spine/Spine_NNNN/top
├── spine/Spine_NNNN/bottom
│
├── bridge_assembler/Spine_NNNN/top/<source>-to-<destination>
├── bridge_assembler/Spine_NNNN/bottom/<source>-to-<destination>
├── bridge_assembler/Spine_NNNN/junction/<source>-to-<destination>
│
├── identity_recompiler/IDNNNNNN
├── endpoint_recompiler/UENNNNNN
│
├── seal/Spine_NNNN
└── archive/bridge_assembler/Spine_NNNN/...
```

### `main`

`main` is the endpoint and workflow authority and the canonical presentation of all chains. It displays nodes, closed bridges, conditionally closed bridges, A-Tierable conditional bridges, bridges under construction, observer route candidates, obstructions, Lean-line deltas, callable archive IDs, clicked-chain progress, and seal status. It does not absorb unfinished construction payloads.

### Observer branches

Observer branches are the B-tier research layer. They explore possible novel routes toward closure without claiming Lean verification or changing a canonical Spine.

An observer may:

- cross-infer candidate nodes and ordered routes;
- derive proposed edge implications in native mathematical language;
- search the identity register, endpoint vault, and bridge archive for useful tools;
- classify unresolved premises as A-Tierable, unknown, or obstructed;
- estimate prospective Lean edge deltas;
- request new endpoints, identities, Spine branches, or Bridge Assembler branches;
- compare several routes and recommend which construction work should be authenticated.

An observer must not:

- mark an edge Lean-closed;
- promote A-tier evidence;
- mutate a Spine layer;
- merge directly into `main` as proof material;
- hide an unresolved premise;
- create any requested construction branch without a separate `BRANCH-AUTHENTICATED` authorization.

Observer derivation proceeds edge by edge. At the first unresolved derivation obstruction, the remaining derivation stops and the blocked edge, cause, and exact unresolved requirement are recorded.

Observer statuses are:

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

`B_TIER_CLICK_CANDIDATE` means the observer has identified a complete native-language route whose remaining premises are all proposed A-Tierable endpoints. It is not a `CLICKED_CHAIN`; clicked status requires Lean-formalized edges and externally verified conditional composition.

Accepted observer output is promoted by requesting separately authenticated Spine, Bridge Assembler, identity, or endpoint branches. The observer branch is then retained for provenance and eventually archived.

### Spine branches

- `spine/Spine_NNNN/top` works backward from the desired target. Each Top node is indexed by the verified or estimated Lean lines from that node to the target.
- `spine/Spine_NNNN/bottom` works forward from an explicit acquisition anchor. Each Bottom node is indexed by the verified or estimated Lean lines needed to acquire that theorem from the anchor.

A Spine is structurally split as:

```text
Bottom anchor → Bottom frontier → junction → Top frontier → target
```

### Bridge Assembler branches

A Bridge Assembler receives only the pinned source endpoint, pinned destination endpoint, and exact target `source → destination`. It constructs exactly one edge.

Every construction edge records:

```text
Δchange = added Lean lines + deleted Lean lines
```

After unconditional integration it records the canonical edge delta:

```text
Δedge = project-owned Lean lines uniquely required by the final edge
```

Once an assembler is externally verified as unconditional, its minimal proof payload is merged into the corresponding Spine layer, the layer is reaudited and reindexed, the bridge receives a callable `BRxxxxxx@version` ID, and the assembler branch is archived.

### Reusable tool branches

- `identity_register` indexes potentially useful identities, inequalities, equivalences, adapters, estimates, theorem references, and candidate Lean signatures. An indexed identity need not already be recompiled.
- `unconditional_endpoints` indexes useful theorem endpoints and exposes lightweight explicit input interfaces. An endpoint may be marked `A_TIERABLE` before its source-matched Lean realization is reconstructed.
- `identity_recompiler/...` and `endpoint_recompiler/...` reconstruct strategically important registered tools into source-matched verified realizations.
- `seal/Spine_NNNN` integrates frozen layers and bridges and performs the final composition, endpoint, premise, and transitive-axiom audits.

A chain is `CLICKED_CHAIN` only when every structural edge exists in Lean, the complete conditional composition reaches the target, no unknown structural gap remains, and every unresolved input is an indexed A-Tierable endpoint. A clicked chain is not yet unconditional or sealed.

## Current Spine states

### Active project

| Field | Current value |
|---|---|
| Project | `DUMMY-CLICK-0000` |
| Active Spine | `Spine_0000` |
| Synthetic target | `∀ n : Nat, (n + 0 = n) ∧ (n = n)` |
| Chain status | `OPEN_CHAIN` |
| Clicked chain | `FALSE` |
| Spine sealed | `FALSE` |
| Active observer branches | 0 |
| Registered observer routes | 0 |
| CI | Not configured |

### `Spine_0000`

```text
BOTTOM
  B000 := True
    └─ E000 [PROPOSED; Δ=?] → B001 := ∀ n : Nat, n = n

JUNCTION
  B001
    └─ E001 [PROPOSED; anticipated UE000001@1; Δ=?]
       → T001 := ∀ n : Nat, n + 0 = n

TOP
  T001
    └─ E002 [PROPOSED; Δ=?] → T000 := Spinal.Dummy.Target
```

| Edge | Layer | Exact signature | State | Lean delta |
|---|---|---|---|---:|
| `Spine_0000:E000` | Bottom | `Spinal.Dummy.E000` | `PROPOSED` | Unknown |
| `Spine_0000:E001` | Junction | `Spinal.Dummy.E001` | `PROPOSED` | Unknown |
| `Spine_0000:E002` | Top | `Spinal.Dummy.E002` | `PROPOSED` | Unknown |

### Endpoint tools

| Endpoint | Statement | State | Realization |
|---|---|---|---|
| `UE000001@1` | `Spinal.Dummy.AddZeroEndpoint.Statement` | `A_TIERABLE` | `PENDING` |

`UE000001@1` is a fixture-only endpoint interface. It is anticipated as the future explicit input for `E001`, but `E001` is not yet conditionally closed.

### Observer state

No observer branch or route candidate currently exists. The observer registry is empty. A future observer may study alternative dummy routes, but creating that observer branch will require an exact branch request followed by `BRANCH-AUTHENTICATED`.

### Bridge accounting

| Class | Count |
|---|---:|
| Closed unconditional bridges | 0 |
| Conditionally closed bridges | 0 |
| A-Tierable conditional bridges | 0 |
| Bridges under construction | 0 |
| Proposed edges | 3 |
| Archived callable bridges | 0 |
| Structural gaps | 3 |

The current repository is therefore a reviewable architecture fixture: node declarations and exact bridge signatures exist, but no edge implementation, external verification receipt, clicked-chain claim, or seal claim has been made.

## Inspection surfaces

- [`ARCHITECTURE.md`](ARCHITECTURE.md) — governing architecture.
- [`Spinal/Registry/SPINES.json`](Spinal/Registry/SPINES.json) — Spine registry.
- [`Spinal/Registry/NODES.json`](Spinal/Registry/NODES.json) — node registry.
- [`Spinal/Registry/EDGES.json`](Spinal/Registry/EDGES.json) — edge states and deltas.
- [`Spinal/Registry/OBSERVERS.json`](Spinal/Registry/OBSERVERS.json) — observer branches and B-tier route candidates.
- [`Spinal/Registry/UNCONDITIONAL_ENDPOINTS.json`](Spinal/Registry/UNCONDITIONAL_ENDPOINTS.json) — endpoint tools.
- [`Spinal/Presentation/CHAINS.md`](Spinal/Presentation/CHAINS.md) — human-readable chain view.
- [`Spinal/Presentation/OBSERVERS.md`](Spinal/Presentation/OBSERVERS.md) — observer-route presentation.
