# Observer routes

Observer branches are the B-tier research layer of SPINAL. They derive possible novel routes toward closure without asserting Lean verification or mutating canonical Spine layers.

## Current state

- Active observer branches: **0**
- Registered B-tier route candidates: **0**
- B-tier click candidates: **0**
- Endpoint requests: **0**
- Construction-branch proposals: **0**
- Recorded first obstructions: **0**

## Evidence boundary

An observer may produce an ordered native-language chain, proposed Lean signatures, A-Tierability classifications, tool-call candidates, and estimated Lean deltas.

It cannot produce any of the following statuses:

```text
FAST_PASS
CONDITIONALLY_CLOSED
CLOSED_UNCONDITIONAL
CLICKED_CHAIN
SPINE_SEALED
```

Those require work on authenticated construction and verification branches.

## Promotion path

```text
observer route candidate
→ user accepts a node, edge, endpoint, or route proposal
→ exact branch request is presented
→ BRANCH-AUTHENTICATED
→ separate construction branch is created
→ observer remains provenance and is eventually archived
```
