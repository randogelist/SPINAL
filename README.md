# SPINAL

SPINAL is a proof-construction architecture for managing Lean theorem chains as nodes, edges, reusable endpoint tools, bridge assemblers, and auditable seals.

This repository currently contains only a synthetic learning project. It makes no substantive mathematical claim and has no CI configured yet.

## Dummy project

The synthetic target is:

```lean
∀ n : Nat, (n + 0 = n) ∧ (n = n)
```

The proposed chain is:

```text
BOTTOM
  B000 := True
    └─ E000 [PROPOSED] → B001 := ∀ n, n = n

JUNCTION
  B001
    └─ E001 [PROPOSED; expects UE000001@1] → T001 := ∀ n, n + 0 = n

TOP
  T001
    └─ E002 [PROPOSED] → T000 := Dummy.Target
```

The conditional closure surface has exact shape:

```lean
(B000 → B001) →
(B001 → T001) →
(T001 → T000) →
B000 → T000
```

## Repository roles

- `main` presents projects, Spines, nodes, edge states, line deltas, endpoint tools, and archived bridges.
- `spine/Spine_NNNN/top` works backward from the target.
- `spine/Spine_NNNN/bottom` works forward from an acquisition anchor.
- `bridge_assembler/...` constructs exactly one missing edge from pinned endpoint declarations.
- `unconditional_endpoints` indexes useful theorem endpoints and later stores verified realizations.
- `identity_register` indexes potentially useful identities, bounds, adapters, and equivalences.
- `seal/Spine_NNNN` performs final integrated composition and audit.

## Current state

- Project: `DUMMY-CLICK-0000`
- Spine: `Spine_0000`
- Chain status: `OPEN_CHAIN`
- Concrete proof claims: none
- CI: not configured
