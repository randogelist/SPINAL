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

An observer reads pinned project state and may use, as research inputs:

- the current `main` node and edge registries;
- one or more pinned Spine revisions;
- indexed identities;
- indexed or realized unconditional endpoints;
- archived callable bridges;
- historical evidence and obstruction reports.

The observer's purpose is to derive an ordered candidate route in native mathematical language. A route packet should identify:

1. entry or source frontier;
2. proposed ordered nodes;
3. proposed edge directions and intended signatures;
4. identities, endpoints, and archived bridges that may support each edge;
5. unresolved premises and their A-Tierability classification;
6. estimated Lean-line deltas;
7. first derivation obstruction, when present;
8. branch requests needed to turn accepted portions into construction work.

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

A `B_TIER_ROUTE_CANDIDATE` is a native-language route with ordered nodes and individually reasoned proposed edges. It is not Lean-closed.

A `B_TIER_CLICK_CANDIDATE` is a B-tier route with no anonymous structural gap and whose remaining assumptions are all proposed indexed A-Tierable endpoints. It is still not a `CLICKED_CHAIN`; clicked status requires exact Lean edges plus externally verified conditional composition.

Observers may request endpoints and may prepare branch proposals. They may not create those branches. Every observer branch and every later Spine, Bridge Assembler, identity, endpoint, or seal branch requires its own exact `BRANCH-AUTHENTICATED` authorization.

Observer output never merges directly into a Spine as proof material. Accepted route components are promoted by opening separately authenticated construction branches. The observer is then retained as provenance and may be archived.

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

An unconditional assembler is merged into the corresponding Spine layer, assigned a bridge ID, and archived.

## Reusable tools

- `IDNNNNNN@v`: potentially useful identity package.
- `UENNNNNN@v`: endpoint tool, possibly A-Tierable before realization.
- `BRNNNNNN@v`: frozen unconditional bridge package.

## Clicked chain

A chain is clicked when every structural edge exists in Lean and every remaining assumption is an explicit indexed A-Tierable endpoint.

```text
B_TIER_CLICK_CANDIDATE
  does not imply
CLICKED_CHAIN

CLICKED_CHAIN
  does not imply
A_TIER_UNCONDITIONAL or SPINE_SEALED
```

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
