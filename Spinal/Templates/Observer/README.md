# Observer branch template

An observer branch B-tier derives possible novel routes toward closure. It is a research and planning branch, not a proof or verification branch.

## Canonical names

```text
observer/global/<route-name>
observer/Spine_NNNN/top/<route-name>
observer/Spine_NNNN/bottom/<route-name>
observer/Spine_NNNN/junction/<route-name>
```

## Required authenticated scope

Before creation, specify:

- exact branch name;
- base branch and revision;
- observer scope: global, top, bottom, or junction;
- Spine identifier when applicable;
- entry/source frontier;
- target/destination frontier;
- registries and archived tools permitted as inputs;
- intended output files;
- archive destination.

Creation requires `BRANCH-AUTHENTICATED`.

## Required outputs

```text
OBSERVATION.md
ROUTE_CANDIDATES.json
ENDPOINT_REQUESTS.json
BRANCH_PROPOSALS.json
OBSTRUCTIONS.md
```

## Derivation discipline

1. Recover pinned nodes, edges, identities, endpoints, and archived bridges.
2. Propose an ordered route.
3. Derive each proposed edge at B-tier in order.
4. Keep every premise explicit.
5. Stop at the first derivation obstruction.
6. Record the blocked edge, cause, and unresolved requirement.
7. Classify unresolved premises as A-Tierable candidate, unknown, or obstructed.
8. Estimate prospective Lean deltas with suffix `E` only.
9. Prepare endpoint and branch requests for accepted construction work.

## Forbidden claims

```text
observer result != Lean proof
observer result != conditional Lean closure
observer result != A-tier evidence
observer result != clicked chain
observer result != sealed Spine
```

Observer output cannot merge directly into a Spine. Accepted work must move through separately authenticated construction branches.
